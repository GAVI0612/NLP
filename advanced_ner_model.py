"""
Advanced NER Model supporting multiple datasets
- BC5CDR (Chemicals + Diseases)
- MedMentions (UMLS)
- i2b2/MIMIC-III (Clinical Notes)
"""

import re
from collections import defaultdict, Counter
from typing import List, Tuple, Dict
import pickle
import os

class AdvancedNERModel:
    """Advanced NER model supporting multiple biomedical datasets."""
    
    def __init__(self):
        self.disease_patterns = defaultdict(set)
        self.chemical_patterns = defaultdict(set)
        self.entity_type_patterns = defaultdict(set)
        self.umls_concepts = {}
        self.chemical_disease_relations = []
        self.common_entities = Counter()
        
        self.type_mapping = {
            'SpecificDisease': 'SpecificDisease',
            'DiseaseClass': 'DiseaseClass',
            'Modifier': 'Disease',
            'CompositeMention': 'Disease',
            'Disease': 'Disease',
            'Chemical': 'Chemical',
            'Drug': 'Chemical',
            'Medication': 'Chemical'
        }
    
    def train_bc5cdr(self, bc5cdr_loader):
        """Train on BC5CDR dataset."""
        print("Training on BC5CDR dataset...")
        data = bc5cdr_loader.load_dataset()
        
        total_entities = 0
        
        for abstract in data['abstracts']:
            # Add chemicals
            for chem in abstract.get('chemicals', []):
                chem_text = chem['text'].lower().strip()
                self.chemical_patterns[chem_text].add('Chemical')
                self.entity_type_patterns['Chemical'].add(chem_text)
                self.common_entities[chem_text] += 1
                total_entities += 1
            
            # Add diseases
            for disease in abstract.get('diseases', []):
                disease_text = disease['text'].lower().strip()
                self.disease_patterns[disease_text].add('Disease')
                self.entity_type_patterns['Disease'].add(disease_text)
                self.common_entities[disease_text] += 1
                total_entities += 1
        
        # Store relations
        self.chemical_disease_relations = data.get('relations', [])
        
        print(f"Trained on {total_entities} BC5CDR entities")
    
    def train_medmentions(self, medmentions_loader):
        """Train on MedMentions dataset."""
        print("Training on MedMentions dataset...")
        data = medmentions_loader.load_dataset()
        
        total_entities = 0
        
        for annotation in data['annotations']:
            entity_text = annotation['text'].lower().strip()
            semantic_type = annotation['semantic_type']
            cui = annotation['cui']
            
            # Map semantic types to our categories
            if 'Disease' in semantic_type or 'Disorder' in semantic_type:
                self.disease_patterns[entity_text].add('Disease')
                self.entity_type_patterns['Disease'].add(entity_text)
            elif 'Chemical' in semantic_type or 'Pharmacologic' in semantic_type:
                self.chemical_patterns[entity_text].add('Chemical')
                self.entity_type_patterns['Chemical'].add(entity_text)
            
            # Store UMLS concepts
            if cui:
                self.umls_concepts[entity_text] = {
                    'cui': cui,
                    'semantic_type': semantic_type,
                    'name': annotation['text']
                }
            
            self.common_entities[entity_text] += 1
            total_entities += 1
        
        print(f"Trained on {total_entities} MedMentions entities")
    
    def train_clinical_notes(self, clinical_loader, nlp_processor):
        """Extract entities from clinical notes."""
        print("Training on clinical notes...")
        data = clinical_loader.load_dataset()
        
        total_entities = 0
        
        for note in data['notes'][:1000]:  # Limit for performance
            text = note.get('text', '')
            if len(text) > 1000:
                text = text[:1000]  # Limit text length
            
            # Use existing NER processor to extract entities
            # This would be enhanced with clinical-specific patterns
            entities = nlp_processor.extract_entities(text)
            
            for entity_text, entity_type, start, end in entities:
                entity_lower = entity_text.lower().strip()
                if entity_type == 'Disease':
                    self.disease_patterns[entity_lower].add('Disease')
                elif entity_type == 'Chemical':
                    self.chemical_patterns[entity_lower].add('Chemical')
                self.common_entities[entity_lower] += 1
                total_entities += 1
        
        print(f"Trained on {total_entities} clinical note entities")
    
    def extract_entities(self, text: str) -> List[Tuple]:
        """Extract both chemical and disease entities from text."""
        entities = []
        text_lower = text.lower()
        
        # Combine all patterns
        all_patterns = {}
        for pattern in self.disease_patterns:
            all_patterns[pattern] = ('Disease', self.disease_patterns[pattern])
        for pattern in self.chemical_patterns:
            all_patterns[pattern] = ('Chemical', self.chemical_patterns[pattern])
        
        # Sort by length (longest first)
        sorted_patterns = sorted(
            all_patterns.keys(),
            key=lambda x: (len(x.split()), len(x)),
            reverse=True
        )
        
        matched_positions = set()
        
        for pattern in sorted_patterns:
            if len(pattern) < 3:
                continue
            
            pattern_lower = pattern.lower()
            start = 0
            
            while True:
                idx = text_lower.find(pattern_lower, start)
                if idx == -1:
                    break
                
                end = idx + len(pattern)
                
                # Check word boundaries
                if (idx == 0 or not text[idx-1].isalnum()) and \
                   (end >= len(text) or not text[end].isalnum()):
                    
                    # Check overlaps
                    overlaps = False
                    for (s, e) in matched_positions:
                        if not (end <= s or idx >= e):
                            overlaps = True
                            break
                    
                    if not overlaps:
                        actual_text = text[idx:end]
                        entity_type, type_set = all_patterns[pattern]
                        entity_type_final = list(type_set)[0] if type_set else entity_type
                        
                        entities.append((actual_text, entity_type_final, idx, end))
                        matched_positions.add((idx, end))
                
                start = idx + 1
        
        # Sort by start position
        return sorted(entities, key=lambda x: x[2])
    
    def extract_chemical_disease_relations(self, text: str, entities: List[Tuple]) -> List[Dict]:
        """Extract potential chemical-disease relations from text."""
        relations = []
        
        chemicals = [e for e in entities if e[1] == 'Chemical']
        diseases = [e for e in entities if e[1] == 'Disease']
        
        # Find nearby chemical-disease pairs
        for chem in chemicals:
            for disease in diseases:
                # Check if they're within reasonable distance (e.g., 200 characters)
                distance = abs(chem[2] - disease[2])
                if distance < 200:
                    relations.append({
                        'chemical': chem[0],
                        'disease': disease[0],
                        'distance': distance,
                        'type': 'Potential Relation'
                    })
        
        return relations
    
    def get_umls_info(self, entity_text: str) -> Dict:
        """Get UMLS concept information for an entity."""
        entity_lower = entity_text.lower().strip()
        return self.umls_concepts.get(entity_lower, {})
    
    def save(self, filepath: str):
        """Save the model."""
        model_data = {
            'disease_patterns': {k: list(v) for k, v in self.disease_patterns.items()},
            'chemical_patterns': {k: list(v) for k, v in self.chemical_patterns.items()},
            'entity_type_patterns': {k: list(v) for k, v in self.entity_type_patterns.items()},
            'common_entities': dict(self.common_entities),
            'umls_concepts': self.umls_concepts,
            'chemical_disease_relations': self.chemical_disease_relations
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load(self, filepath: str):
        """Load the model."""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
                self.disease_patterns = defaultdict(set, {
                    k: set(v) if isinstance(v, (list, set, tuple)) else {v}
                    for k, v in model_data['disease_patterns'].items()
                })
                self.chemical_patterns = defaultdict(set, {
                    k: set(v) if isinstance(v, (list, set, tuple)) else {v}
                    for k, v in model_data['chemical_patterns'].items()
                })
                self.entity_type_patterns = defaultdict(set, {
                    k: set(v) if isinstance(v, (list, set, tuple)) else {v}
                    for k, v in model_data['entity_type_patterns'].items()
                })
                self.common_entities = Counter(model_data['common_entities'])
                self.umls_concepts = model_data.get('umls_concepts', {})
                self.chemical_disease_relations = model_data.get('chemical_disease_relations', [])












