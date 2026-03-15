import re
import os
from typing import List, Tuple, Dict
from collections import Counter

class NCBIDatasetLoader:
    """Loader for NCBI Disease Corpus dataset."""
    
    def __init__(self, dataset_path: str):
        self.dataset_path = dataset_path
        self.training_file = os.path.join(dataset_path, "NCBI_corpus_training.txt")
        self.testing_file = os.path.join(dataset_path, "NCBI_corpus_testing.txt")
        self.development_file = os.path.join(dataset_path, "NCBI_corpus_development.txt")
    
    def parse_line(self, line: str) -> Dict:
        """Parse a single line from the corpus file."""
        # Split by tab: ID, title, abstract
        parts = line.strip().split('\t')
        if len(parts) < 3:
            return None
        
        pubmed_id = parts[0]
        title = parts[1]
        abstract = parts[2]
        full_text = title + " " + abstract
        
        # Extract entities using regex
        entities = []
        entity_pattern = r'<category="([^"]+)">([^<]+)</category>'
        
        for match in re.finditer(entity_pattern, full_text):
            entity_type = match.group(1)
            entity_text = match.group(2)
            start_pos = match.start()
            end_pos = match.end()
            
            # Find actual text position (without tags)
            text_before = full_text[:start_pos]
            # Remove all tags before this position to get actual text position
            text_before_clean = re.sub(r'<category="[^"]+">|</category>', '', text_before)
            actual_start = len(text_before_clean)
            actual_end = actual_start + len(entity_text)
            
            entities.append({
                'text': entity_text,
                'type': entity_type,
                'start': actual_start,
                'end': actual_end
            })
        
        # Remove tags from text
        clean_text = re.sub(r'<category="[^"]+">|</category>', '', full_text)
        
        return {
            'pubmed_id': pubmed_id,
            'title': title,
            'abstract': abstract,
            'text': clean_text,
            'entities': entities
        }
    
    def load_file(self, filepath: str) -> List[Dict]:
        """Load and parse a corpus file."""
        if not os.path.exists(filepath):
            return []
        
        data = []
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                parsed = self.parse_line(line)
                if parsed:
                    data.append(parsed)
        
        return data
    
    def load_all(self) -> Dict[str, List[Dict]]:
        """Load all corpus files."""
        return {
            'training': self.load_file(self.training_file),
            'testing': self.load_file(self.testing_file),
            'development': self.load_file(self.development_file)
        }
    
    def get_statistics(self) -> Dict:
        """Get dataset statistics."""
        all_data = self.load_all()
        
        stats = {
            'training': len(all_data['training']),
            'testing': len(all_data['testing']),
            'development': len(all_data['development']),
            'total_abstracts': 0,
            'total_entities': 0,
            'entity_types': Counter(),
            'unique_diseases': set(),
            'avg_entities_per_abstract': 0
        }
        
        all_entities = []
        for split_name, split_data in all_data.items():
            stats['total_abstracts'] += len(split_data)
            for item in split_data:
                entities = item.get('entities', [])
                stats['total_entities'] += len(entities)
                all_entities.extend(entities)
                
                for entity in entities:
                    stats['entity_types'][entity['type']] += 1
                    stats['unique_diseases'].add(entity['text'].lower())
        
        if stats['total_abstracts'] > 0:
            stats['avg_entities_per_abstract'] = stats['total_entities'] / stats['total_abstracts']
        
        stats['unique_disease_count'] = len(stats['unique_diseases'])
        stats['entity_type_distribution'] = dict(stats['entity_types'])
        
        return stats
    
    def get_sample_texts(self, n: int = 5) -> List[Dict]:
        """Get sample texts from the dataset."""
        all_data = self.load_all()
        all_texts = []
        
        for split_data in all_data.values():
            all_texts.extend(split_data)
        
        # Return first n samples
        return all_texts[:n]
    
    def extract_entities_from_text(self, text: str, entities: List[Dict]) -> List[Tuple]:
        """Convert entity format to (text, type, start, end) tuples."""
        result = []
        for entity in entities:
            result.append((
                entity['text'],
                entity['type'],
                entity['start'],
                entity['end']
            ))
        return result












