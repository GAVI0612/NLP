import re
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.tag import pos_tag
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from collections import Counter

# Try to import spacy (optional)
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
    spacy = None

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

# Try to load spaCy model, fallback to basic if not available
nlp_spacy = None
if SPACY_AVAILABLE:
    try:
        nlp_spacy = spacy.load("en_core_web_sm")
    except OSError:
        SPACY_AVAILABLE = False
        print("spaCy model not found. Using keyword matching for NER. Install with: python -m spacy download en_core_web_sm")
else:
    print("spaCy not installed. Using keyword matching for NER. Install with: pip install spacy")

class NLPProcessor:
    """NLP Processor for healthcare text analysis with optional NER model."""
    
    def __init__(self, ner_model=None):
        """Initialize NLP processor with optional NER model.
        
        Args:
            ner_model: Optional trained NER model for entity extraction.
        """
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.ner_model = ner_model
        
        # Medical/disease keywords for basic NER (fallback if spaCy and model not available)
        self.disease_keywords = {
            'diabetes', 'hypertension', 'cancer', 'melanoma', 'asthma', 'copd',
            'pneumonia', 'cardiovascular', 'disease', 'disorder', 'syndrome',
            'infection', 'tumor', 'tumour', 'malignant', 'benign', 'carcinoma',
            'leukemia', 'lymphoma', 'arthritis', 'osteoporosis', 'alzheimer',
            'parkinson', 'epilepsy', 'migraine', 'stroke', 'heart', 'attack',
            'myocardial', 'infarction', 'pulmonary', 'respiratory', 'chronic',
            'acute', 'diabetes mellitus', 'type 2', 'type 1', 'breast cancer',
            'lung cancer', 'skin cancer', 'prostate cancer', 'colorectal cancer'
        }
        
        # POS tag descriptions
        self.pos_descriptions = {
            'CC': 'Coordinating conjunction',
            'CD': 'Cardinal number',
            'DT': 'Determiner',
            'EX': 'Existential there',
            'FW': 'Foreign word',
            'IN': 'Preposition or subordinating conjunction',
            'JJ': 'Adjective',
            'JJR': 'Adjective, comparative',
            'JJS': 'Adjective, superlative',
            'LS': 'List item marker',
            'MD': 'Modal',
            'NN': 'Noun, singular or mass',
            'NNS': 'Noun, plural',
            'NNP': 'Proper noun, singular',
            'NNPS': 'Proper noun, plural',
            'PDT': 'Predeterminer',
            'POS': 'Possessive ending',
            'PRP': 'Personal pronoun',
            'PRP$': 'Possessive pronoun',
            'RB': 'Adverb',
            'RBR': 'Adverb, comparative',
            'RBS': 'Adverb, superlative',
            'RP': 'Particle',
            'SYM': 'Symbol',
            'TO': 'to',
            'UH': 'Interjection',
            'VB': 'Verb, base form',
            'VBD': 'Verb, past tense',
            'VBG': 'Verb, gerund or present participle',
            'VBN': 'Verb, past participle',
            'VBP': 'Verb, non-3rd person singular present',
            'VBZ': 'Verb, 3rd person singular present',
            'WDT': 'Wh-determiner',
            'WP': 'Wh-pronoun',
            'WP$': 'Possessive wh-pronoun',
            'WRB': 'Wh-adverb'
        }
    
    def tokenize(self, text):
        """Tokenize text into words."""
        return word_tokenize(text.lower())
    
    def preprocess(self, text, remove_stopwords=False, lemmatize=False):
        """Preprocess text: lowercase, remove punctuation, optionally remove stopwords and lemmatize."""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^\w\s]', '', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords if requested
        if remove_stopwords:
            tokens = [token for token in tokens if token not in self.stop_words]
        
        # Lemmatize if requested
        if lemmatize:
            tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
        
        return ' '.join(tokens)
    
    def get_pos_tags(self, text):
        """Get part-of-speech tags for text."""
        tokens = word_tokenize(text)
        pos_tags = pos_tag(tokens)
        
        result = []
        for token, tag in pos_tags:
            description = self.pos_descriptions.get(tag, 'Unknown')
            result.append((token, tag, description))
        
        return result
    
    def analyze_text(self, text):
        """Comprehensive text analysis."""
        tokens = self.tokenize(text)
        pos_tags = self.get_pos_tags(text)
        preprocessed = self.preprocess(text)
        
        # Calculate statistics
        sentences = sent_tokenize(text)
        word_lengths = [len(word) for word in tokens if word.isalpha()]
        avg_word_length = sum(word_lengths) / len(word_lengths) if word_lengths else 0
        
        statistics = {
            'char_count': len(text),
            'word_count': len(tokens),
            'sentence_count': len(sentences),
            'avg_word_length': avg_word_length
        }
        
        return {
            'tokens': tokens,
            'pos_tags': pos_tags,
            'preprocessed': preprocessed,
            'statistics': statistics
        }
    
    def extract_entities_spacy(self, text):
        """Extract entities using spaCy (if available)."""
        if not SPACY_AVAILABLE or nlp_spacy is None:
            return []
        
        doc = nlp_spacy(text)
        entities = []
        
        for ent in doc.ents:
            # Map spaCy labels to our disease categories
            if ent.label_ in ['DISEASE', 'MEDICAL_CONDITION'] or any(
                keyword in ent.text.lower() for keyword in self.disease_keywords
            ):
                entity_type = self._classify_disease_type(ent.text)
                entities.append((ent.text, entity_type, ent.start_char, ent.end_char))
        
        return entities
    
    def extract_entities_keyword(self, text):
        """Extract entities using keyword matching (fallback method)."""
        entities = []
        text_lower = text.lower()
        
        # Check for multi-word disease terms first
        for keyword in sorted(self.disease_keywords, key=len, reverse=True):
            keyword_lower = keyword.lower()
            if keyword_lower in text_lower:
                # Find all occurrences
                start = 0
                while True:
                    idx = text_lower.find(keyword_lower, start)
                    if idx == -1:
                        break
                    
                    # Check if it's a word boundary
                    if (idx == 0 or not text[idx-1].isalnum()) and \
                       (idx + len(keyword) == len(text) or not text[idx + len(keyword)].isalnum()):
                        # Find the actual case in text
                        end = idx + len(keyword)
                        actual_text = text[idx:end]
                        entity_type = self._classify_disease_type(actual_text)
                        entities.append((actual_text, entity_type, idx, end))
                    
                    start = idx + 1
        
        # Remove overlapping entities (keep longer ones)
        entities = self._remove_overlapping_entities(entities)
        
        return entities
    
    def extract_entities(self, text):
        """Extract disease entities from text."""
        # Try trained model first
        if self.ner_model:
            entities = self.ner_model.extract_entities(text)
            if entities:
                return entities
        
        # Try spaCy second
        if SPACY_AVAILABLE:
            entities = self.extract_entities_spacy(text)
            if entities:
                return entities
        
        # Fallback to keyword matching
        return self.extract_entities_keyword(text)
    
    def _classify_disease_type(self, entity_text):
        """Classify disease entity into type."""
        entity_lower = entity_text.lower()
        
        # Specific disease patterns
        if any(term in entity_lower for term in ['type 1', 'type 2', 'type i', 'type ii', 
                                                  'malignant', 'benign', 'carcinoma', 
                                                  'melanoma', 'leukemia', 'lymphoma']):
            return 'SpecificDisease'
        
        # Disease class patterns
        if any(term in entity_lower for term in ['diseases', 'disorders', 'syndromes', 
                                                  'conditions', 'cardiovascular', 
                                                  'respiratory', 'metabolic']):
            return 'DiseaseClass'
        
        # Default to Disease
        return 'Disease'
    
    def _remove_overlapping_entities(self, entities):
        """Remove overlapping entities, keeping longer ones."""
        if not entities:
            return []
        
        # Sort by length (descending) and start position
        entities_sorted = sorted(entities, key=lambda x: (x[2], -(x[3] - x[2])))
        
        result = []
        for entity in entities_sorted:
            start, end = entity[2], entity[3]
            
            # Check if it overlaps with any existing entity
            overlaps = False
            for existing in result:
                ex_start, ex_end = existing[2], existing[3]
                if not (end <= ex_start or start >= ex_end):
                    overlaps = True
                    break
            
            if not overlaps:
                result.append(entity)
        
        # Sort by start position
        return sorted(result, key=lambda x: x[2])
    
    def highlight_entities(self, text, entities):
        """Create HTML with highlighted entities."""
        if not entities:
            return text
        
        # Sort entities by start position (reverse for replacement)
        entities_sorted = sorted(entities, key=lambda x: x[2], reverse=True)
        
        # Color mapping for entity types
        colors = {
            'Disease': '#FF6B6B',
            'DiseaseClass': '#4ECDC4',
            'SpecificDisease': '#45B7D1'
        }
        
        highlighted_text = text
        for entity, entity_type, start, end in entities_sorted:
            color = colors.get(entity_type, '#95A5A6')
            entity_html = f'<mark style="background-color: {color}; padding: 2px 4px; border-radius: 3px; font-weight: bold;">{entity} ({entity_type})</mark>'
            highlighted_text = highlighted_text[:start] + entity_html + highlighted_text[end:]
        
        return highlighted_text

