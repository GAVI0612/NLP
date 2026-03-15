import re
from collections import defaultdict, Counter
from typing import List, Tuple, Dict
import pickle
import os

class SimpleNERModel:
    """Simple rule-based and pattern-matching NER model trained on NCBI corpus."""
    
    def __init__(self):
        self.disease_patterns = defaultdict(set)
        self.entity_type_patterns = defaultdict(set)
        self.common_diseases = Counter()
        self.type_mapping = {
            'SpecificDisease': 'SpecificDisease',
            'DiseaseClass': 'DiseaseClass',
            'Modifier': 'Disease',
            'CompositeMention': 'Disease',
            'Disease': 'Disease'
        }
    
    def train(self, dataset_loader, dataset_path: str):
        """Train the model on the NCBI corpus."""
        print("Training NER model on NCBI Disease Corpus...")
        
        all_data = dataset_loader.load_all()
        total_entities = 0
        
        for split_name, split_data in all_data.items():
            for item in split_data:
                entities = item.get('entities', [])
                for entity in entities:
                    entity_text = entity['text'].lower().strip()
                    entity_type = entity['type']
                    
                    # Map entity types
                    mapped_type = self.type_mapping.get(entity_type, 'Disease')
                    
                    # Store patterns
                    self.disease_patterns[entity_text].add(mapped_type)
                    self.entity_type_patterns[mapped_type].add(entity_text)
                    self.common_diseases[entity_text] += 1
                    total_entities += 1
        
        print(f"Trained on {total_entities} entities")
        print(f"Learned {len(self.disease_patterns)} unique disease mentions")
    
    def extract_entities(self, text: str) -> List[Tuple]:
        """Extract entities from text."""
        entities = []
        text_lower = text.lower()
        
        # Sort patterns by length (longest first) to match multi-word entities first
        sorted_patterns = sorted(
            self.disease_patterns.keys(),
            key=lambda x: (len(x.split()), len(x)),
            reverse=True
        )
        
        matched_positions = set()
        
        for pattern in sorted_patterns:
            if len(pattern) < 3:  # Skip very short patterns
                continue
            
            # Find all occurrences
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
                    
                    # Check if this position overlaps with already matched entities
                    overlaps = False
                    for (s, e) in matched_positions:
                        if not (end <= s or idx >= e):
                            overlaps = True
                            break
                    
                    if not overlaps:
                        # Get actual text from original (preserving case)
                        actual_text = text[idx:end]
                        entity_types = self.disease_patterns[pattern]
                        
                        # Use the most common type, or default to Disease
                        entity_type = list(entity_types)[0] if entity_types else 'Disease'
                        
                        entities.append((actual_text, entity_type, idx, end))
                        matched_positions.add((idx, end))
                
                start = idx + 1
        
        # Sort by start position
        entities.sort(key=lambda x: x[2])
        
        return entities
    
    def save(self, filepath: str):
        """Save the model to disk."""
        model_data = {
            'disease_patterns': {k: list(v) for k, v in self.disease_patterns.items()},
            'entity_type_patterns': {k: list(v) for k, v in self.entity_type_patterns.items()},
            'common_diseases': dict(self.common_diseases)
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load(self, filepath: str):
        """Load the model from disk."""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
                self.disease_patterns = defaultdict(set, {
                    k: set(v) if isinstance(v, (list, set, tuple)) else {v}
                    for k, v in model_data['disease_patterns'].items()
                })
                self.entity_type_patterns = defaultdict(set, {
                    k: set(v) if isinstance(v, (list, set, tuple)) else {v}
                    for k, v in model_data['entity_type_patterns'].items()
                })
                self.common_diseases = Counter(model_data['common_diseases'])

