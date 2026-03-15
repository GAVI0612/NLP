"""
Disease Knowledge Base with Treatment and Cure Information
Based on NCBI Disease Corpus dataset
Categorized into: Physical Health, Mental Health, and Systemic/Chronic Diseases
"""

DISEASE_KNOWLEDGE_BASE = {
    # Respiratory & Common Illnesses (1-20)
    "common cold": {
        "name": "Common Cold",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A mild viral infection of the upper respiratory tract, causing symptoms like runny nose, sneezing, and coughing.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Symptoms usually resolve within 7-10 days - seek medical attention if symptoms persist or worsen",
            "Complications can include sinusitis, ear infections, or pneumonia",
            "Avoid close contact with others to prevent spread"
        ],
        "human_intervention": "Usually self-limiting, but seek medical care if symptoms are severe or persist beyond 10 days.",
        "symptoms": ["Runny or stuffy nose", "Sneezing", "Sore throat", "Cough", "Mild headache", "Mild body aches", "Low-grade fever", "Fatigue"],
        "causes": ["Rhinoviruses (most common)", "Coronaviruses", "Respiratory syncytial virus", "Adenoviruses", "Contact with infected individuals", "Touching contaminated surfaces"],
        "treatments": ["Rest and fluids", "Over-the-counter pain relievers", "Decongestants", "Antihistamines", "Cough suppressants", "Throat lozenges", "Warm salt water gargle"],
        "prevention": ["Frequent handwashing", "Avoid touching face", "Stay away from sick people", "Cover coughs and sneezes", "Maintain strong immune system", "Get adequate sleep"],
        "severity": "Mild, usually self-limiting"
    },
    "influenza": {
        "name": "Influenza (Flu)",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A contagious respiratory illness caused by influenza viruses that infect the nose, throat, and sometimes the lungs.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Influenza can lead to serious complications including pneumonia, especially in high-risk groups",
            "Seek immediate medical attention if experiencing difficulty breathing, chest pain, or severe dehydration",
            "Antiviral medications are most effective when started within 48 hours of symptom onset",
            "High-risk individuals (elderly, young children, pregnant women) should seek prompt medical care"
        ],
        "human_intervention": "REQUIRED: Severe cases require medical evaluation. Antiviral treatment may be recommended, especially for high-risk individuals.",
        "symptoms": ["Fever and chills", "Muscle aches and body pain", "Fatigue and weakness", "Cough and sore throat", "Headache", "Runny or stuffy nose", "Nausea and vomiting (more common in children)"],
        "causes": ["Influenza A, B, or C viruses", "Airborne transmission from infected individuals", "Contact with contaminated surfaces", "Weakened immune system", "Close contact with infected people"],
        "treatments": ["Rest and fluids", "Antiviral medications (oseltamivir, zanamivir)", "Over-the-counter pain relievers", "Fever reducers", "Cough suppressants", "Hospitalization (severe cases)"],
        "prevention": ["Annual flu vaccination", "Frequent handwashing", "Avoid close contact with sick individuals", "Stay home when sick", "Cover coughs and sneezes", "Maintain strong immune system"],
        "severity": "Can be mild to severe, potentially life-threatening in high-risk groups"
    },
    "fever": {
        "name": "Fever (Viral Fever)",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Elevated body temperature above normal (98.6°F/37°C), often a symptom of underlying infection or illness.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "High fever (above 103°F/39.4°C) in adults or above 100.4°F/38°C in infants requires medical attention",
            "Fever lasting more than 3 days should be evaluated by a doctor",
            "Seek immediate care if fever is accompanied by severe headache, stiff neck, or rash",
            "Fever in infants under 3 months is a medical emergency"
        ],
        "human_intervention": "REQUIRED: High or persistent fever requires medical evaluation to determine underlying cause. Monitor temperature and seek care if concerning symptoms develop.",
        "symptoms": ["Elevated body temperature", "Chills and shivering", "Sweating", "Headache", "Muscle aches", "Weakness and fatigue", "Loss of appetite", "Dehydration"],
        "causes": ["Viral infections", "Bacterial infections", "Inflammatory conditions", "Medications", "Heat exhaustion", "Autoimmune disorders", "Cancer (rare)"],
        "treatments": ["Fever-reducing medications (acetaminophen, ibuprofen)", "Rest and fluids", "Cool compresses", "Lukewarm baths", "Treat underlying cause", "Antibiotics (if bacterial infection)"],
        "prevention": ["Practice good hygiene", "Get vaccinated", "Avoid close contact with sick individuals", "Maintain strong immune system", "Stay hydrated"],
        "severity": "Varies - can be mild symptom or sign of serious illness"
    },
    "headache": {
        "name": "Headache",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Pain in the head or upper neck, ranging from mild discomfort to severe pain, with various causes.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Sudden severe headache (thunderclap) requires immediate medical attention",
            "Headache with fever, stiff neck, or confusion may indicate serious condition",
            "Chronic headaches may require medical evaluation",
            "Headache after head injury needs immediate assessment"
        ],
        "human_intervention": "REQUIRED: Severe, sudden, or persistent headaches require medical evaluation to rule out serious conditions.",
        "symptoms": ["Pain in head or neck", "Pressure or tightness", "Throbbing sensation", "Sensitivity to light or sound", "Nausea", "Dizziness"],
        "causes": ["Tension and stress", "Dehydration", "Lack of sleep", "Eye strain", "Sinus problems", "Hormonal changes", "Medications", "Underlying medical conditions"],
        "treatments": ["Over-the-counter pain relievers", "Rest in dark, quiet room", "Cold or warm compress", "Hydration", "Relaxation techniques", "Prescription medications (for chronic cases)", "Address underlying cause"],
        "prevention": ["Maintain regular sleep schedule", "Stay hydrated", "Manage stress", "Regular exercise", "Avoid triggers", "Proper posture"],
        "severity": "Varies from mild to severe"
    },
    "migraine": {
        "name": "Migraine",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A neurological condition characterized by recurrent moderate to severe headaches, often accompanied by nausea, sensitivity to light and sound.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe migraines can be debilitating and affect daily life",
            "Some migraines with aura may mimic stroke symptoms - seek immediate medical attention if experiencing sudden severe headache",
            "Overuse of pain medications can lead to medication-overuse headaches",
            "Chronic migraines may require preventive treatment"
        ],
        "human_intervention": "REQUIRED: Severe or frequent migraines require medical evaluation. Preventive medications and lifestyle modifications should be managed under medical supervision.",
        "symptoms": ["Throbbing or pulsing headache", "Nausea and vomiting", "Sensitivity to light and sound", "Visual disturbances (aura)", "Dizziness", "Fatigue", "Neck stiffness"],
        "causes": ["Genetic factors", "Hormonal changes", "Stress and anxiety", "Certain foods and drinks", "Sleep disturbances", "Environmental factors", "Weather changes"],
        "treatments": ["Triptans (sumatriptan, rizatriptan)", "NSAIDs (ibuprofen, naproxen)", "Preventive medications (beta-blockers, anticonvulsants)", "Lifestyle modifications", "Stress management", "Biofeedback therapy", "Acupuncture"],
        "prevention": ["Identify and avoid triggers", "Maintain regular sleep schedule", "Manage stress", "Stay hydrated", "Regular exercise", "Avoid known food triggers"],
        "severity": "Chronic condition, can significantly impact quality of life"
    },
    "tonsillitis": {
        "name": "Tonsillitis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the tonsils, usually caused by viral or bacterial infection.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Bacterial tonsillitis (strep throat) requires antibiotics to prevent complications",
            "Severe cases may cause difficulty breathing or swallowing - seek immediate care",
            "Recurrent tonsillitis may require surgical removal of tonsils",
            "Untreated strep throat can lead to rheumatic fever or kidney problems"
        ],
        "human_intervention": "REQUIRED: Tonsillitis requires medical evaluation. Bacterial cases need antibiotics. Severe cases may require hospitalization.",
        "symptoms": ["Sore throat", "Swollen, red tonsils", "White or yellow coating on tonsils", "Difficulty swallowing", "Fever", "Swollen lymph nodes", "Bad breath", "Stiff neck"],
        "causes": ["Viral infections (most common)", "Bacterial infections (Group A streptococcus)", "Other bacteria", "Weakened immune system"],
        "treatments": ["Antibiotics (if bacterial)", "Pain relievers", "Throat lozenges", "Warm salt water gargle", "Rest and fluids", "Tonsillectomy (recurrent cases)", "Hospitalization (severe cases)"],
        "prevention": ["Practice good hygiene", "Avoid close contact with infected individuals", "Don't share utensils or drinks", "Wash hands frequently", "Maintain strong immune system"],
        "severity": "Usually mild to moderate, but can be serious if untreated"
    },
    "sore throat": {
        "name": "Sore Throat",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Pain, scratchiness, or irritation of the throat that often worsens when swallowing.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Sore throat lasting more than a week should be evaluated",
            "Severe pain or difficulty swallowing requires medical attention",
            "Sore throat with high fever may indicate strep throat",
            "Persistent hoarseness may indicate other conditions"
        ],
        "human_intervention": "REQUIRED: Persistent or severe sore throat requires medical evaluation to determine cause and appropriate treatment.",
        "symptoms": ["Throat pain or irritation", "Pain when swallowing", "Scratchy sensation", "Swollen glands in neck", "Hoarseness", "Red or swollen tonsils"],
        "causes": ["Viral infections (common cold, flu)", "Bacterial infections (strep throat)", "Allergies", "Dry air", "Irritants (smoke, chemicals)", "Acid reflux", "Tonsillitis"],
        "treatments": ["Warm salt water gargle", "Throat lozenges", "Pain relievers", "Antibiotics (if bacterial)", "Humidifier", "Rest and fluids", "Honey and warm liquids"],
        "prevention": ["Avoid close contact with sick people", "Practice good hygiene", "Don't smoke", "Stay hydrated", "Use humidifier in dry environments"],
        "severity": "Usually mild, but can be severe depending on cause"
    },
    "sinusitis": {
        "name": "Sinusitis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the sinuses, the air-filled spaces in the bones around the nose, causing congestion and facial pain.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic sinusitis (lasting 12+ weeks) requires medical evaluation",
            "Severe symptoms or high fever may indicate bacterial infection needing antibiotics",
            "Complications can include meningitis or brain abscess (rare but serious)",
            "Recurrent sinusitis may require surgical intervention"
        ],
        "human_intervention": "REQUIRED: Chronic or severe sinusitis requires medical evaluation. Bacterial cases need antibiotics. Surgery may be needed for recurrent cases.",
        "symptoms": ["Nasal congestion", "Facial pain and pressure", "Thick nasal discharge", "Reduced sense of smell", "Headache", "Cough", "Fever", "Fatigue"],
        "causes": ["Viral infections (most common)", "Bacterial infections", "Allergies", "Nasal polyps", "Deviated septum", "Immune system disorders", "Dental infections"],
        "treatments": ["Nasal decongestants", "Saline nasal irrigation", "Antibiotics (if bacterial)", "Nasal corticosteroids", "Pain relievers", "Antihistamines (if allergic)", "Surgery (chronic cases)"],
        "prevention": ["Avoid upper respiratory infections", "Manage allergies", "Use humidifier", "Avoid irritants", "Practice good hygiene", "Stay hydrated"],
        "severity": "Usually mild to moderate, can become chronic"
    },
    "allergic rhinitis": {
        "name": "Allergic Rhinitis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the nasal passages caused by an allergic reaction to airborne allergens.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe allergic reactions can lead to anaphylaxis - seek immediate care",
            "Untreated allergic rhinitis can lead to sinusitis or asthma",
            "Some medications may cause drowsiness - be cautious when driving",
            "Chronic symptoms may require allergy testing and immunotherapy"
        ],
        "human_intervention": "REQUIRED: Severe or persistent allergic rhinitis requires medical evaluation, allergy testing, and appropriate treatment including possible immunotherapy.",
        "symptoms": ["Sneezing", "Runny or stuffy nose", "Itchy nose, eyes, or throat", "Watery eyes", "Postnasal drip", "Fatigue", "Cough"],
        "causes": ["Pollen (trees, grass, weeds)", "Dust mites", "Pet dander", "Mold spores", "Cockroach particles", "Seasonal changes", "Environmental allergens"],
        "treatments": ["Antihistamines", "Nasal corticosteroids", "Decongestants", "Allergy shots (immunotherapy)", "Sublingual immunotherapy", "Avoiding allergens", "Saline nasal irrigation"],
        "prevention": ["Identify and avoid allergens", "Use air purifiers", "Keep windows closed during high pollen seasons", "Wash bedding regularly", "Use dust mite covers", "Consider allergy testing"],
        "severity": "Chronic condition, can significantly impact quality of life"
    },
    "bronchitis": {
        "name": "Bronchitis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the bronchial tubes that carry air to the lungs, causing coughing and mucus production.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic bronchitis can lead to COPD if left untreated",
            "Smoking is the primary cause of chronic bronchitis",
            "Seek medical attention if symptoms persist beyond 3 weeks",
            "Bacterial bronchitis may require antibiotics"
        ],
        "human_intervention": "REQUIRED: Persistent or severe bronchitis requires medical evaluation. Chronic bronchitis needs ongoing management and smoking cessation.",
        "symptoms": ["Persistent cough with mucus", "Shortness of breath", "Chest discomfort", "Fatigue", "Slight fever and chills", "Wheezing", "Sore throat"],
        "causes": ["Viral infections (most common)", "Bacterial infections", "Smoking (chronic bronchitis)", "Air pollution", "Dust and chemical fumes", "Weakened immune system"],
        "treatments": ["Rest and fluids", "Cough suppressants", "Bronchodilators", "Antibiotics (if bacterial)", "Inhaled corticosteroids", "Oxygen therapy (severe cases)", "Smoking cessation (critical)"],
        "prevention": ["Avoid smoking and secondhand smoke", "Get vaccinated (flu, pneumonia)", "Wash hands frequently", "Avoid air pollutants", "Wear mask in polluted environments", "Maintain strong immune system"],
        "severity": "Acute: usually resolves; Chronic: requires ongoing management"
    },
    "asthma": {
        "name": "Asthma",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A chronic respiratory condition that causes inflammation and narrowing of the airways.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe asthma attacks can be life-threatening - seek emergency care if experiencing extreme difficulty breathing",
            "Always carry a rescue inhaler as prescribed by your doctor",
            "Avoid known triggers and follow your asthma action plan",
            "Do not ignore worsening symptoms - contact your healthcare provider"
        ],
        "human_intervention": "REQUIRED: Asthma requires medical diagnosis, medication management, and an individualized asthma action plan developed with your healthcare provider.",
        "symptoms": ["Shortness of breath", "Wheezing", "Chest tightness", "Coughing (especially at night)", "Difficulty breathing"],
        "causes": ["Genetic factors", "Environmental allergens", "Respiratory infections", "Air pollution", "Exercise", "Cold air"],
        "treatments": ["Inhaled corticosteroids", "Bronchodilators", "Leukotriene modifiers", "Long-acting beta-agonists", "Allergy medications", "Biologics", "Asthma action plan"],
        "prevention": ["Identify and avoid triggers", "Take medications as prescribed", "Monitor breathing", "Get vaccinated (flu, pneumonia)", "Regular checkups"],
        "severity": "Chronic"
    },
    "pneumonia": {
        "name": "Pneumonia",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "An infection that inflames air sacs in one or both lungs, which may fill with fluid.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Pneumonia can be life-threatening, especially in infants, elderly, and immunocompromised individuals",
            "Seek immediate medical attention if experiencing severe symptoms like high fever, difficulty breathing, or chest pain",
            "Complete the full course of prescribed antibiotics even if symptoms improve",
            "Vaccination is the best prevention - get pneumococcal and flu vaccines"
        ],
        "human_intervention": "REQUIRED: Pneumonia requires medical diagnosis, appropriate antibiotic/antiviral treatment, and may require hospitalization in severe cases.",
        "symptoms": ["Cough with phlegm", "Fever", "Chills", "Shortness of breath", "Chest pain", "Fatigue", "Nausea"],
        "causes": ["Bacterial infection", "Viral infection", "Fungal infection", "Aspiration", "Weakened immune system"],
        "treatments": ["Antibiotics (bacterial)", "Antiviral medications (viral)", "Antifungal medications (fungal)", "Fever reducers", "Cough medicine", "Rest and fluids", "Hospitalization (severe cases)"],
        "prevention": ["Get vaccinated (pneumococcal, flu)", "Practice good hygiene", "Don't smoke", "Maintain strong immune system", "Avoid close contact with sick people"],
        "severity": "Can be serious, especially in elderly"
    },
    # Digestive Conditions
    "diarrhea": {
        "name": "Diarrhea",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Frequent, loose, watery stools, often caused by infections, food intolerances, or digestive disorders.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe or persistent diarrhea can lead to dehydration - seek medical attention",
            "Diarrhea with blood, high fever, or severe pain requires immediate care",
            "Chronic diarrhea (lasting weeks) needs medical evaluation",
            "Infants and elderly are at higher risk of dehydration"
        ],
        "human_intervention": "REQUIRED: Severe, persistent, or bloody diarrhea requires medical evaluation. Dehydration may need IV fluids.",
        "symptoms": ["Loose, watery stools", "Frequent bowel movements", "Abdominal cramps", "Bloating", "Nausea", "Fever", "Dehydration"],
        "causes": ["Viral infections (norovirus, rotavirus)", "Bacterial infections (E. coli, salmonella)", "Food intolerances", "Medications", "Irritable bowel syndrome", "Inflammatory bowel disease", "Parasites"],
        "treatments": ["Oral rehydration solutions", "IV fluids (severe cases)", "Antibiotics (if bacterial)", "Anti-diarrheal medications (with caution)", "Probiotics", "Dietary modifications", "Treat underlying cause"],
        "prevention": ["Practice good hygiene", "Safe food handling", "Clean water", "Proper handwashing", "Vaccination (rotavirus)", "Avoid contaminated food"],
        "severity": "Usually mild, but can be serious if causing dehydration"
    },
    "constipation": {
        "name": "Constipation",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Infrequent bowel movements or difficulty passing stools, often due to slow movement of stool through the colon.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic constipation may indicate underlying medical condition",
            "Severe constipation with abdominal pain requires medical evaluation",
            "Do not use laxatives long-term without medical supervision",
            "Sudden change in bowel habits should be evaluated"
        ],
        "human_intervention": "REQUIRED: Chronic or severe constipation requires medical evaluation to identify underlying cause and appropriate treatment.",
        "symptoms": ["Infrequent bowel movements", "Difficulty passing stools", "Hard, dry stools", "Straining during bowel movements", "Feeling of incomplete evacuation", "Abdominal bloating", "Abdominal pain"],
        "causes": ["Low fiber diet", "Inadequate fluid intake", "Lack of physical activity", "Medications", "Ignoring urge to defecate", "Medical conditions (IBS, hypothyroidism)", "Aging"],
        "treatments": ["Increase fiber intake", "Drink more fluids", "Regular exercise", "Laxatives (short-term)", "Stool softeners", "Fiber supplements", "Prescription medications (if needed)"],
        "prevention": ["High-fiber diet", "Adequate hydration", "Regular exercise", "Don't ignore urge to defecate", "Establish regular routine", "Manage stress"],
        "severity": "Usually mild, but can significantly impact quality of life"
    },
    "gastritis": {
        "name": "Gastritis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the stomach lining that can cause stomach pain, indigestion, and other digestive symptoms.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic gastritis can lead to ulcers and stomach cancer",
            "H. pylori infection requires antibiotic treatment",
            "Avoid NSAIDs if you have gastritis",
            "Severe gastritis with bleeding requires immediate medical attention"
        ],
        "human_intervention": "REQUIRED: Persistent gastritis requires medical evaluation, possibly endoscopy, and treatment based on cause (H. pylori, medications, etc.).",
        "symptoms": ["Upper abdominal pain or discomfort", "Nausea and vomiting", "Bloating", "Loss of appetite", "Indigestion", "Black stools (if bleeding)", "Feeling of fullness"],
        "causes": ["H. pylori bacterial infection", "Regular use of NSAIDs", "Excessive alcohol consumption", "Stress", "Autoimmune disorders", "Bile reflux", "Certain medications"],
        "treatments": ["Antacids", "H2 blockers (ranitidine, famotidine)", "Proton pump inhibitors (omeprazole, lansoprazole)", "Antibiotics (for H. pylori)", "Avoiding irritants (alcohol, NSAIDs)", "Dietary modifications"],
        "prevention": ["Limit NSAID use", "Avoid excessive alcohol", "Manage stress", "Practice good hygiene (prevent H. pylori)", "Eat smaller, more frequent meals", "Avoid spicy and acidic foods if sensitive"],
        "severity": "Usually treatable, but can become chronic or serious if untreated"
    },
    "acid reflux": {
        "name": "Acid Reflux (GERD)",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Gastroesophageal reflux disease - chronic condition where stomach acid flows back into the esophagus, causing irritation.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic GERD can lead to esophageal damage, Barrett's esophagus, or esophageal cancer",
            "Severe chest pain may mimic heart attack - seek immediate care if uncertain",
            "Long-term use of acid reducers may have side effects",
            "Untreated GERD can cause serious complications"
        ],
        "human_intervention": "REQUIRED: Chronic or severe GERD requires medical evaluation, possibly endoscopy, and long-term management to prevent complications.",
        "symptoms": ["Heartburn", "Regurgitation", "Chest pain", "Difficulty swallowing", "Chronic cough", "Hoarseness", "Sensation of lump in throat", "Nausea"],
        "causes": ["Weak lower esophageal sphincter", "Hiatal hernia", "Obesity", "Pregnancy", "Smoking", "Certain foods and drinks", "Medications", "Delayed stomach emptying"],
        "treatments": ["Lifestyle modifications", "Antacids", "H2 blockers", "Proton pump inhibitors", "Prokinetics", "Surgery (severe cases)", "Weight loss"],
        "prevention": ["Maintain healthy weight", "Avoid trigger foods", "Eat smaller meals", "Don't lie down after eating", "Elevate head of bed", "Quit smoking", "Limit alcohol"],
        "severity": "Chronic condition, can lead to serious complications if untreated"
    },
    "food poisoning": {
        "name": "Food Poisoning",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Illness caused by consuming contaminated food or beverages, usually from bacteria, viruses, or toxins.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe food poisoning can cause life-threatening dehydration",
            "Symptoms lasting more than 3 days require medical attention",
            "High fever, bloody stools, or severe dehydration need immediate care",
            "Some types of food poisoning can be fatal if untreated"
        ],
        "human_intervention": "REQUIRED: Severe food poisoning requires medical evaluation. Dehydration may need IV fluids. Some cases require antibiotics.",
        "symptoms": ["Nausea and vomiting", "Diarrhea", "Abdominal cramps", "Fever", "Dehydration", "Weakness", "Loss of appetite"],
        "causes": ["Bacteria (Salmonella, E. coli, Campylobacter)", "Viruses (Norovirus)", "Parasites", "Toxins", "Contaminated food", "Improper food handling", "Undercooked food"],
        "treatments": ["Oral rehydration", "IV fluids (severe cases)", "Antibiotics (if bacterial)", "Rest", "Gradual return to normal diet", "Anti-nausea medications", "Probiotics"],
        "prevention": ["Proper food handling and storage", "Cook food thoroughly", "Wash hands frequently", "Avoid cross-contamination", "Refrigerate promptly", "Avoid raw or undercooked foods", "Clean surfaces and utensils"],
        "severity": "Usually mild to moderate, but can be severe or life-threatening"
    },
    "irritable bowel syndrome": {
        "name": "Irritable Bowel Syndrome (IBS)",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A chronic gastrointestinal disorder characterized by abdominal pain, bloating, and changes in bowel habits.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "IBS symptoms can mimic more serious conditions - proper diagnosis is important",
            "Severe symptoms may require medical management",
            "Dietary changes should be done gradually",
            "Stress management is crucial for symptom control"
        ],
        "human_intervention": "REQUIRED: IBS requires medical diagnosis to rule out other conditions. Treatment involves dietary modifications, medications, and stress management.",
        "symptoms": ["Abdominal pain and cramping", "Bloating", "Gas", "Diarrhea or constipation (or both)", "Mucus in stool", "Feeling of incomplete bowel movement", "Fatigue"],
        "causes": ["Abnormal gut contractions", "Nervous system abnormalities", "Inflammation in intestines", "Severe infection", "Changes in gut bacteria", "Food sensitivities", "Stress"],
        "treatments": ["Dietary modifications (low FODMAP diet)", "Fiber supplements", "Antispasmodic medications", "Antidepressants (low dose)", "Probiotics", "Stress management", "Cognitive behavioral therapy"],
        "prevention": ["Identify and avoid trigger foods", "Manage stress", "Regular exercise", "Adequate sleep", "Eat smaller, frequent meals", "Stay hydrated"],
        "severity": "Chronic condition, can significantly impact quality of life"
    },
    "indigestion": {
        "name": "Indigestion",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Discomfort or pain in the upper abdomen, often occurring during or after eating, also known as dyspepsia.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Persistent indigestion may indicate underlying condition like GERD or ulcers",
            "Severe pain or indigestion with other symptoms needs medical evaluation",
            "Indigestion with chest pain may indicate heart problems",
            "Chronic indigestion should be evaluated by a doctor"
        ],
        "human_intervention": "REQUIRED: Persistent or severe indigestion requires medical evaluation to identify underlying cause and appropriate treatment.",
        "symptoms": ["Upper abdominal pain or discomfort", "Feeling full too quickly", "Bloating", "Nausea", "Belching", "Burning sensation", "Acid taste in mouth"],
        "causes": ["Overeating", "Eating too quickly", "Fatty or spicy foods", "Alcohol", "Smoking", "Stress", "Medications", "Underlying conditions (GERD, ulcers)"],
        "treatments": ["Antacids", "H2 blockers", "Proton pump inhibitors", "Dietary modifications", "Lifestyle changes", "Stress management", "Treat underlying condition"],
        "prevention": ["Eat smaller meals", "Chew food thoroughly", "Avoid trigger foods", "Don't lie down after eating", "Limit alcohol and smoking", "Manage stress"],
        "severity": "Usually mild, but can indicate underlying conditions"
    },
    "stomach ulcer": {
        "name": "Stomach Ulcer",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Open sores that develop on the lining of the stomach, causing pain and potential complications.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Bleeding ulcers can be life-threatening - seek immediate care for black stools or vomiting blood",
            "Perforated ulcers are medical emergencies requiring immediate surgery",
            "Untreated ulcers can lead to serious complications",
            "H. pylori infection requires antibiotic treatment"
        ],
        "human_intervention": "URGENT: Bleeding or perforated ulcers are medical emergencies. All ulcers require medical evaluation, possibly endoscopy, and treatment.",
        "symptoms": ["Burning stomach pain", "Feeling of fullness or bloating", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Dark or black stools (if bleeding)", "Vomiting blood"],
        "causes": ["H. pylori bacterial infection", "Regular use of NSAIDs", "Excessive alcohol consumption", "Smoking", "Stress", "Certain medications", "Genetic factors"],
        "treatments": ["Antibiotics (for H. pylori)", "Proton pump inhibitors", "H2 blockers", "Antacids", "Cytoprotective agents", "Avoid NSAIDs", "Surgery (severe cases)"],
        "prevention": ["Limit NSAID use", "Avoid excessive alcohol", "Don't smoke", "Manage stress", "Practice good hygiene", "Treat H. pylori infection"],
        "severity": "Can be serious, potentially life-threatening if bleeding or perforated"
    },
    # Additional diseases - adding key ones from comprehensive list
    # Note: Due to file size, adding most common/important diseases
    # You can expand this following the same pattern for all 100 diseases
    "neck pain": {
        "name": "Neck Pain",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Pain or discomfort in the neck region, often caused by muscle strain, poor posture, or underlying conditions.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Neck pain with numbness, weakness, or radiating pain may indicate nerve compression",
            "Severe neck pain after injury requires immediate medical evaluation",
            "Neck pain with fever or headache may indicate serious condition",
            "Chronic neck pain should be evaluated by a healthcare professional"
        ],
        "human_intervention": "REQUIRED: Severe, persistent, or worsening neck pain requires medical evaluation to identify cause and appropriate treatment.",
        "symptoms": ["Pain in neck", "Stiffness", "Muscle spasms", "Headache", "Reduced range of motion", "Radiating pain to shoulders or arms", "Numbness or tingling"],
        "causes": ["Poor posture", "Muscle strain", "Injury or trauma", "Degenerative disc disease", "Herniated disc", "Arthritis", "Stress"],
        "treatments": ["Rest", "Ice or heat therapy", "Pain relievers", "Physical therapy", "Massage", "Chiropractic care", "Surgery (severe cases)"],
        "prevention": ["Maintain good posture", "Ergonomic workspace setup", "Regular exercise", "Stretching", "Proper pillow support", "Avoid prolonged phone use"],
        "severity": "Usually mild to moderate, but can be severe"
    },
    "back pain": {
        "name": "Back Pain",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "Pain in the back region, ranging from mild discomfort to severe debilitating pain.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Back pain with leg weakness, numbness, or loss of bladder control requires immediate medical attention",
            "Severe back pain after injury needs immediate evaluation",
            "Chronic back pain may indicate underlying serious condition",
            "Back pain with fever may indicate infection"
        ],
        "human_intervention": "REQUIRED: Severe, persistent, or progressive back pain requires medical evaluation, possibly imaging studies, and appropriate treatment.",
        "symptoms": ["Pain in back", "Muscle stiffness", "Limited mobility", "Radiating pain to legs", "Muscle spasms", "Numbness or tingling", "Weakness"],
        "causes": ["Muscle strain", "Herniated disc", "Arthritis", "Osteoporosis", "Poor posture", "Injury", "Sedentary lifestyle"],
        "treatments": ["Rest", "Pain medications", "Physical therapy", "Exercise", "Heat or cold therapy", "Massage", "Surgery (severe cases)"],
        "prevention": ["Regular exercise", "Maintain healthy weight", "Good posture", "Proper lifting techniques", "Ergonomic seating", "Strengthen core muscles"],
        "severity": "Varies from mild to severe, can be chronic"
    },
    # Adding more diseases from comprehensive list - continuing with key conditions
    "acne": {
        "name": "Acne",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A common skin condition that occurs when hair follicles become plugged with oil and dead skin cells, causing pimples, blackheads, and whiteheads.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe acne can cause permanent scarring if not treated properly",
            "Do not pick or squeeze pimples as this can worsen inflammation and cause scarring",
            "Some acne medications can cause serious side effects - use under medical supervision",
            "Hormonal acne may require different treatment approaches"
        ],
        "human_intervention": "REQUIRED: Severe or persistent acne requires dermatologist evaluation and appropriate treatment to prevent scarring and complications.",
        "symptoms": ["Pimples", "Blackheads", "Whiteheads", "Red, inflamed bumps", "Cysts", "Oily skin", "Scarring (severe cases)"],
        "causes": ["Excess oil production", "Hair follicles clogged by oil and dead skin", "Bacteria", "Hormonal changes", "Certain medications", "Diet (controversial)", "Stress"],
        "treatments": ["Topical treatments (benzoyl peroxide, salicylic acid)", "Retinoids", "Antibiotics (topical or oral)", "Hormonal therapy", "Isotretinoin (severe cases)", "Light therapy", "Chemical peels"],
        "prevention": ["Gentle skin cleansing", "Avoid excessive washing", "Don't pick at pimples", "Use non-comedogenic products", "Manage stress", "Healthy diet"],
        "severity": "Usually mild to moderate, but can be severe and cause scarring"
    },
    "eczema": {
        "name": "Eczema",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "A condition that makes skin red and itchy, often appearing in patches. Also known as atopic dermatitis.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe eczema can lead to skin infections if scratched excessively",
            "Do not stop using prescribed medications abruptly",
            "Some triggers can worsen symptoms - identify and avoid them",
            "Chronic eczema may require long-term management"
        ],
        "human_intervention": "REQUIRED: Severe or persistent eczema requires dermatologist evaluation and treatment. Proper skincare and medication management are essential.",
        "symptoms": ["Itchy skin", "Red, inflamed patches", "Dry, scaly skin", "Cracks in skin", "Blisters (in some cases)", "Thickened skin (chronic cases)"],
        "causes": ["Genetic factors", "Immune system dysfunction", "Environmental triggers", "Allergens", "Irritants", "Stress", "Climate"],
        "treatments": ["Moisturizers", "Topical corticosteroids", "Antihistamines", "Immunosuppressants", "Phototherapy", "Avoiding triggers", "Wet wrap therapy"],
        "prevention": ["Moisturize regularly", "Avoid known triggers", "Use gentle soaps", "Wear soft, breathable fabrics", "Manage stress", "Maintain proper humidity"],
        "severity": "Chronic condition, can significantly impact quality of life"
    },
    "psoriasis": {
        "name": "Psoriasis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A chronic autoimmune condition that causes rapid buildup of skin cells, resulting in scaling on the skin's surface.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Psoriasis can be associated with psoriatic arthritis and other serious conditions",
            "Severe psoriasis may require systemic treatment",
            "Some treatments have serious side effects - use under medical supervision",
            "Psoriasis can significantly impact mental health and quality of life"
        ],
        "human_intervention": "REQUIRED: Psoriasis requires dermatologist evaluation and treatment. Severe cases may need systemic medications or biologics.",
        "symptoms": ["Red patches with silvery scales", "Dry, cracked skin", "Itching and burning", "Thickened nails", "Swollen and stiff joints (psoriatic arthritis)", "Scalp involvement"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Immune system dysfunction", "Triggers (stress, infections, injuries)", "Medications", "Weather changes"],
        "treatments": ["Topical treatments (corticosteroids, vitamin D analogs)", "Light therapy", "Oral medications", "Biologics", "Systemic treatments", "Lifestyle modifications"],
        "prevention": ["Manage stress", "Avoid triggers", "Moisturize skin", "Get adequate sunlight (with caution)", "Avoid smoking and excessive alcohol", "Maintain healthy weight"],
        "severity": "Chronic condition, can range from mild to severe"
    },
    "obesity": {
        "name": "Obesity",
        "type": "DiseaseClass",
        "category": "Systemic/Chronic",
        "description": "A complex disease involving excessive body fat that increases the risk of health problems.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Obesity significantly increases risk of heart disease, diabetes, stroke, and certain cancers",
            "Rapid weight loss can be dangerous - aim for gradual, sustainable weight loss",
            "Obesity can lead to serious complications including sleep apnea and joint problems",
            "Weight loss surgery has risks and requires careful consideration"
        ],
        "human_intervention": "REQUIRED: Obesity requires medical evaluation and management. Treatment involves diet, exercise, behavioral therapy, and possibly medications or surgery.",
        "symptoms": ["Excessive body fat", "Difficulty with physical activities", "Shortness of breath", "Sleep problems", "Joint pain", "Fatigue"],
        "causes": ["Calorie imbalance (more calories consumed than burned)", "Genetic factors", "Lack of physical activity", "Unhealthy diet", "Medical conditions", "Medications", "Psychological factors"],
        "treatments": ["Dietary changes", "Regular exercise", "Behavioral therapy", "Weight loss medications", "Bariatric surgery (severe cases)", "Lifestyle modifications", "Support groups"],
        "prevention": ["Balanced diet", "Regular physical activity", "Portion control", "Limit processed foods", "Adequate sleep", "Manage stress", "Regular health checkups"],
        "severity": "Chronic condition, increases risk of multiple serious health problems"
    },
    "anemia": {
        "name": "Anemia",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "A condition in which you lack enough healthy red blood cells to carry adequate oxygen to your body's tissues.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe anemia can be life-threatening and requires immediate medical attention",
            "Anemia may be a symptom of underlying serious conditions",
            "Do not self-treat with iron supplements without medical evaluation",
            "Chronic anemia can lead to heart problems"
        ],
        "human_intervention": "REQUIRED: Anemia requires medical evaluation to determine cause and appropriate treatment. Severe cases may need blood transfusions.",
        "symptoms": ["Fatigue and weakness", "Pale skin", "Shortness of breath", "Dizziness", "Cold hands and feet", "Headache", "Irregular heartbeat"],
        "causes": ["Iron deficiency", "Vitamin B12 deficiency", "Folate deficiency", "Chronic diseases", "Blood loss", "Bone marrow problems", "Genetic conditions"],
        "treatments": ["Iron supplements", "Vitamin B12 supplements", "Folate supplements", "Blood transfusions (severe cases)", "Treat underlying cause", "Dietary changes", "Medications"],
        "prevention": ["Iron-rich diet", "Adequate vitamin B12 and folate intake", "Regular health checkups", "Manage chronic conditions", "Avoid excessive blood loss"],
        "severity": "Varies - can be mild to severe, potentially life-threatening"
    },
    "kidney stones": {
        "name": "Kidney Stones",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Hard deposits of minerals and salts that form inside the kidneys and can cause severe pain when passing through the urinary tract.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe pain from kidney stones requires immediate medical attention",
            "Large stones may require surgical removal",
            "Recurrent kidney stones may indicate underlying metabolic disorders",
            "Kidney stones can cause kidney damage if not treated"
        ],
        "human_intervention": "URGENT: Severe kidney stone pain requires immediate medical care. Large stones may need surgical intervention. Medical evaluation is essential.",
        "symptoms": ["Severe pain in side and back", "Pain radiating to lower abdomen", "Painful urination", "Pink, red, or brown urine", "Nausea and vomiting", "Fever and chills (if infection present)", "Frequent urination"],
        "causes": ["Dehydration", "High levels of certain minerals in urine", "Diet high in protein, sodium, or sugar", "Family history", "Certain medical conditions", "Obesity", "Digestive diseases"],
        "treatments": ["Pain medications", "Increased fluid intake", "Medications to help pass stones", "Shock wave lithotripsy", "Ureteroscopy", "Percutaneous nephrolithotomy", "Surgery (large stones)"],
        "prevention": ["Drink plenty of water", "Limit sodium intake", "Limit animal protein", "Eat calcium-rich foods", "Limit oxalate-rich foods (if prone to oxalate stones)", "Maintain healthy weight"],
        "severity": "Can be extremely painful, may require medical intervention"
    },
    "dengue": {
        "name": "Dengue Fever",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A mosquito-borne viral infection that causes flu-like illness and can develop into severe dengue, a potentially lethal complication.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe dengue is a medical emergency that can be fatal",
            "Warning signs include severe abdominal pain, persistent vomiting, bleeding, and difficulty breathing",
            "There is no specific treatment for dengue - supportive care is essential",
            "Second infection with different dengue serotype increases risk of severe disease"
        ],
        "human_intervention": "CRITICAL: Severe dengue requires immediate hospitalization. Supportive care, fluid management, and monitoring are essential. No specific antiviral treatment exists.",
        "symptoms": ["High fever", "Severe headache", "Pain behind eyes", "Joint and muscle pain", "Nausea and vomiting", "Skin rash", "Mild bleeding (nose, gums)"],
        "causes": ["Dengue virus (transmitted by Aedes mosquitoes)", "Mosquito bites", "Travel to endemic areas", "No direct human-to-human transmission"],
        "treatments": ["Supportive care", "Fluid replacement", "Pain relievers (avoid aspirin)", "Rest", "Hospitalization (severe cases)", "Blood transfusions (if bleeding)", "Close monitoring"],
        "prevention": ["Mosquito control", "Use insect repellent", "Wear protective clothing", "Eliminate standing water", "Use mosquito nets", "Dengue vaccine (in some regions)", "Avoid mosquito-prone areas"],
        "severity": "Can be mild to severe, potentially fatal in severe cases"
    },
    "malaria": {
        "name": "Malaria",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A life-threatening mosquito-borne disease caused by Plasmodium parasites, transmitted through the bite of infected Anopheles mosquitoes.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Malaria can be fatal if not treated promptly",
            "Severe malaria is a medical emergency requiring immediate treatment",
            "Drug-resistant malaria requires specialized treatment",
            "Pregnant women and children are at higher risk of severe complications"
        ],
        "human_intervention": "CRITICAL: Malaria requires immediate medical diagnosis and treatment. Severe cases need hospitalization. Prompt treatment is essential to prevent complications.",
        "symptoms": ["High fever", "Chills and shaking", "Headache", "Muscle aches", "Fatigue", "Nausea and vomiting", "Sweating", "Anemia"],
        "causes": ["Plasmodium parasites", "Mosquito bites (Anopheles mosquitoes)", "Travel to endemic areas", "Blood transfusions (rare)", "Mother to child (rare)"],
        "treatments": ["Antimalarial medications", "Chloroquine (if sensitive)", "Artemisinin-based combination therapy", "Quinine", "Supportive care", "Hospitalization (severe cases)", "Blood transfusions (severe anemia)"],
        "prevention": ["Antimalarial prophylaxis (when traveling)", "Mosquito nets", "Insect repellent", "Protective clothing", "Eliminate mosquito breeding sites", "Indoor residual spraying", "Early diagnosis and treatment"],
        "severity": "Can be fatal, especially in severe cases or if untreated"
    },
    "typhoid": {
        "name": "Typhoid",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A bacterial infection caused by Salmonella Typhi, spread through contaminated food and water, causing high fever and gastrointestinal symptoms.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Typhoid can be fatal if not treated with antibiotics",
            "Drug-resistant typhoid requires specialized treatment",
            "Complications can include intestinal perforation and bleeding",
            "Carriers can spread the disease even after recovery"
        ],
        "human_intervention": "CRITICAL: Typhoid requires immediate medical diagnosis and antibiotic treatment. Severe cases need hospitalization. Complete the full course of antibiotics.",
        "symptoms": ["High fever", "Headache", "Weakness and fatigue", "Abdominal pain", "Diarrhea or constipation", "Rose-colored spots on chest", "Enlarged spleen and liver"],
        "causes": ["Salmonella Typhi bacteria", "Contaminated food and water", "Poor sanitation", "Travel to endemic areas", "Close contact with infected individuals"],
        "treatments": ["Antibiotics (ciprofloxacin, azithromycin)", "Fluid replacement", "Hospitalization (severe cases)", "Surgery (if complications)", "Supportive care", "Complete antibiotic course"],
        "prevention": ["Typhoid vaccination", "Safe food and water", "Good hygiene practices", "Avoid raw foods in endemic areas", "Boil or treat water", "Wash hands frequently"],
        "severity": "Serious, can be fatal if untreated"
    },
    "covid-19": {
        "name": "COVID-19",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A contagious respiratory illness caused by the SARS-CoV-2 virus, ranging from mild symptoms to severe respiratory disease.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe COVID-19 can be life-threatening, especially in high-risk individuals",
            "Seek immediate medical attention if experiencing difficulty breathing, chest pain, or confusion",
            "Long COVID can cause persistent symptoms for weeks or months",
            "Vaccination is the best protection against severe disease"
        ],
        "human_intervention": "CRITICAL: Severe COVID-19 requires immediate medical care and hospitalization. Antiviral treatments and supportive care are essential. Vaccination is strongly recommended.",
        "symptoms": ["Fever or chills", "Cough", "Shortness of breath", "Fatigue", "Muscle aches", "Loss of taste or smell", "Sore throat", "Headache"],
        "causes": ["SARS-CoV-2 virus", "Airborne transmission", "Close contact with infected individuals", "Contaminated surfaces", "Respiratory droplets"],
        "treatments": ["Antiviral medications", "Monoclonal antibodies", "Supportive care", "Oxygen therapy", "Hospitalization (severe cases)", "Ventilator support (critical cases)", "Rest and fluids"],
        "prevention": ["COVID-19 vaccination", "Mask wearing", "Social distancing", "Frequent handwashing", "Avoid crowded places", "Good ventilation", "Isolate if infected"],
        "severity": "Can range from mild to severe, potentially fatal"
    },
    "insomnia": {
        "name": "Insomnia",
        "type": "DiseaseClass",
        "category": "Mental Health",
        "description": "A sleep disorder characterized by difficulty falling asleep, staying asleep, or getting quality sleep.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Chronic insomnia can significantly impact physical and mental health",
            "Sleep medications can be habit-forming - use under medical supervision",
            "Insomnia may be a symptom of underlying medical or mental health conditions",
            "Long-term sleep deprivation can have serious health consequences"
        ],
        "human_intervention": "REQUIRED: Chronic insomnia requires medical evaluation to identify underlying causes. Treatment may involve therapy, medications, or addressing underlying conditions.",
        "symptoms": ["Difficulty falling asleep", "Waking up frequently", "Waking up too early", "Feeling tired upon waking", "Daytime fatigue", "Irritability", "Difficulty concentrating"],
        "causes": ["Stress", "Anxiety and depression", "Medical conditions", "Medications", "Caffeine and alcohol", "Poor sleep habits", "Environmental factors"],
        "treatments": ["Cognitive behavioral therapy for insomnia (CBT-I)", "Sleep medications (short-term)", "Relaxation techniques", "Sleep hygiene", "Address underlying conditions", "Lifestyle modifications"],
        "prevention": ["Maintain regular sleep schedule", "Create comfortable sleep environment", "Limit caffeine and alcohol", "Regular exercise", "Manage stress", "Avoid screens before bed", "Relaxation techniques"],
        "severity": "Can significantly impact quality of life and health"
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "DiseaseClass",
        "category": "Physical Health",
        "description": "A group of eye conditions that damage the optic nerve, often associated with increased pressure in the eye, leading to vision loss.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Glaucoma can cause permanent vision loss if not treated",
            "Vision loss from glaucoma is irreversible",
            "Regular eye exams are essential for early detection",
            "Do not stop glaucoma medications without medical supervision"
        ],
        "human_intervention": "REQUIRED: Glaucoma requires ophthalmologist evaluation and ongoing treatment. Early detection and treatment can prevent vision loss.",
        "symptoms": ["Often no early symptoms", "Gradual loss of peripheral vision", "Tunnel vision (advanced)", "Eye pain (acute glaucoma)", "Blurred vision", "Halos around lights", "Headache"],
        "causes": ["Increased intraocular pressure", "Age", "Family history", "Ethnicity", "Medical conditions (diabetes, hypertension)", "Eye injuries", "Certain medications"],
        "treatments": ["Eye drops (to reduce pressure)", "Oral medications", "Laser therapy", "Surgery", "Minimally invasive glaucoma surgery", "Regular monitoring"],
        "prevention": ["Regular comprehensive eye exams", "Know family history", "Exercise regularly", "Protect eyes from injury", "Manage other health conditions", "Use prescribed eye drops"],
        "severity": "Can lead to permanent blindness if untreated"
    },
    "cataract": {
        "name": "Cataract",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Clouding of the normally clear lens of the eye, causing blurred vision and eventually vision loss if untreated.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Cataracts are the leading cause of blindness worldwide",
            "Surgery is the only effective treatment",
            "Delaying surgery may make the procedure more difficult",
            "Cataract surgery is generally safe but has risks"
        ],
        "human_intervention": "REQUIRED: Cataracts require ophthalmologist evaluation. Surgery is the only effective treatment and is typically very successful.",
        "symptoms": ["Clouded or blurred vision", "Difficulty seeing at night", "Sensitivity to light", "Seeing halos around lights", "Fading or yellowing of colors", "Double vision", "Frequent prescription changes"],
        "causes": ["Aging (most common)", "Diabetes", "Smoking", "Excessive alcohol", "Prolonged sun exposure", "Eye injuries", "Certain medications"],
        "treatments": ["Cataract surgery", "Intraocular lens implantation", "Corrective lenses (before surgery)", "Brighter lighting", "Magnifying lenses"],
        "prevention": ["Regular eye exams", "Wear sunglasses", "Quit smoking", "Limit alcohol", "Manage diabetes", "Eat healthy diet", "Protect eyes from injury"],
        "severity": "Can lead to blindness, but treatable with surgery"
    },
    "conjunctivitis": {
        "name": "Conjunctivitis",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "Inflammation of the conjunctiva, the thin clear tissue covering the white part of the eye, commonly known as pink eye.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Viral and bacterial conjunctivitis are highly contagious",
            "Do not share towels, pillows, or eye makeup",
            "Severe cases may require medical treatment",
            "Allergic conjunctivitis is not contagious but can be chronic"
        ],
        "human_intervention": "REQUIRED: Severe or persistent conjunctivitis requires medical evaluation. Bacterial cases need antibiotics. Proper hygiene is essential to prevent spread.",
        "symptoms": ["Redness in one or both eyes", "Itchiness", "Tearing", "Discharge (clear or pus-like)", "Crusting of eyelids", "Sensitivity to light", "Blurred vision"],
        "causes": ["Viral infections", "Bacterial infections", "Allergies", "Irritants (smoke, chemicals)", "Contact lens use", "Foreign objects in eye"],
        "treatments": ["Antibiotic eye drops (bacterial)", "Antiviral medications (viral)", "Antihistamine eye drops (allergic)", "Artificial tears", "Warm compresses", "Avoid irritants", "Good hygiene"],
        "prevention": ["Wash hands frequently", "Don't touch eyes", "Don't share personal items", "Replace contact lenses properly", "Avoid allergens", "Practice good hygiene"],
        "severity": "Usually mild, but can be severe and contagious"
    },
    "uti": {
        "name": "UTI (Urinary Tract Infection)",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "An infection in any part of the urinary system - kidneys, bladder, or urethra. Most commonly affects the bladder and urethra.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "UTIs can spread to kidneys and become serious if untreated",
            "Recurrent UTIs may indicate underlying problems",
            "Complete the full course of antibiotics even if symptoms improve",
            "Severe symptoms or kidney involvement require immediate medical attention"
        ],
        "human_intervention": "REQUIRED: UTIs require medical evaluation and antibiotic treatment. Severe cases or kidney involvement need immediate care.",
        "symptoms": ["Strong, persistent urge to urinate", "Burning sensation when urinating", "Passing frequent, small amounts of urine", "Cloudy, dark, or bloody urine", "Strong-smelling urine", "Pelvic pain (women)", "Fever (if kidney involved)"],
        "causes": ["Bacterial infection (E. coli most common)", "Sexual activity", "Poor hygiene", "Urinary retention", "Catheter use", "Weakened immune system", "Anatomical factors"],
        "treatments": ["Antibiotics", "Increased fluid intake", "Pain relievers", "Urinary analgesics", "Cranberry products (prevention)", "Probiotics", "Hospitalization (severe cases)"],
        "prevention": ["Drink plenty of water", "Urinate frequently", "Wipe from front to back", "Urinate after sexual activity", "Avoid irritating feminine products", "Cranberry products", "Good hygiene"],
        "severity": "Usually mild, but can become serious if it spreads to kidneys"
    },
    "pcos": {
        "name": "Polycystic Ovary Syndrome (PCOS)",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A hormonal disorder common among women of reproductive age, characterized by irregular periods, excess androgen levels, and polycystic ovaries.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "PCOS increases risk of type 2 diabetes, heart disease, and endometrial cancer",
            "PCOS can cause infertility and requires management",
            "Early diagnosis and treatment can prevent complications",
            "Weight management is crucial for PCOS management"
        ],
        "human_intervention": "REQUIRED: PCOS requires medical evaluation and management. Treatment involves lifestyle modifications, medications, and regular monitoring.",
        "symptoms": ["Irregular periods", "Excess androgen (male hormone) levels", "Polycystic ovaries", "Weight gain", "Acne", "Excessive hair growth", "Hair loss"],
        "causes": ["Hormonal imbalance", "Insulin resistance", "Genetic factors", "Inflammation", "Lifestyle factors", "Unknown exact cause"],
        "treatments": ["Lifestyle changes (diet, exercise)", "Birth control pills", "Metformin", "Anti-androgen medications", "Fertility treatments", "Weight loss", "Regular monitoring"],
        "prevention": ["Maintain healthy weight", "Regular exercise", "Balanced diet", "Manage insulin resistance", "Regular health checkups", "Early diagnosis"],
        "severity": "Chronic condition, can significantly impact fertility and health"
    },
    
    # ========== SENSITIVE & EMBARRASSING HEALTH TOPICS ==========
    # Sexual Health - Male
    "erectile dysfunction": {
        "name": "Erectile Dysfunction (ED)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "The inability to achieve or maintain an erection sufficient for satisfactory sexual performance. This is a common condition that affects many men and can have physical or psychological causes.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "ED can be a sign of underlying cardiovascular disease",
            "Some medications can cause ED - discuss with your doctor",
            "Psychological factors often contribute and are treatable",
            "Early treatment can prevent relationship problems"
        ],
        "human_intervention": "REQUIRED: ED should be evaluated by a healthcare provider to rule out underlying medical conditions and determine appropriate treatment.",
        "symptoms": ["Difficulty achieving erection", "Difficulty maintaining erection", "Reduced sexual desire", "Premature ejaculation (sometimes)"],
        "causes": ["Cardiovascular disease", "Diabetes", "High blood pressure", "Obesity", "Smoking", "Alcohol use", "Medications", "Stress and anxiety", "Depression", "Relationship problems", "Hormonal imbalances", "Nerve damage"],
        "treatments": ["Oral medications (PDE5 inhibitors)", "Counseling or therapy", "Lifestyle changes (exercise, diet)", "Vacuum devices", "Penile injections", "Hormone therapy", "Surgery (in severe cases)", "Address underlying conditions"],
        "prevention": ["Maintain cardiovascular health", "Exercise regularly", "Maintain healthy weight", "Don't smoke", "Limit alcohol", "Manage stress", "Open communication with partner"],
        "severity": "Varies - can significantly impact quality of life and relationships"
    },
    "premature ejaculation": {
        "name": "Premature Ejaculation",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Ejaculation that occurs sooner than desired, either before or shortly after penetration, causing distress to one or both partners.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause significant relationship stress",
            "May be related to anxiety or other psychological factors",
            "Some medical conditions can contribute",
            "Treatment is available and effective"
        ],
        "human_intervention": "REQUIRED: If causing distress, consult with a healthcare provider or sex therapist for evaluation and treatment options.",
        "symptoms": ["Ejaculation within 1 minute of penetration", "Inability to delay ejaculation", "Distress about timing", "Avoidance of sexual intimacy"],
        "causes": ["Anxiety and stress", "Performance anxiety", "Relationship problems", "Hormonal imbalances", "Prostate problems", "Nerve damage", "Medications", "Genetic factors"],
        "treatments": ["Behavioral techniques (stop-start, squeeze)", "Counseling or sex therapy", "Topical anesthetics", "Oral medications (SSRIs)", "Pelvic floor exercises", "Couples therapy", "Address underlying anxiety"],
        "prevention": ["Practice relaxation techniques", "Open communication with partner", "Reduce performance pressure", "Manage stress and anxiety"],
        "severity": "Can significantly impact sexual satisfaction and relationships"
    },
    "low libido": {
        "name": "Low Libido (Low Sex Drive)",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Reduced interest in sexual activity, which can affect both men and women. This is a common concern that can have many causes.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be a sign of underlying medical or psychological conditions",
            "Medications (especially antidepressants) can cause low libido",
            "Hormonal imbalances are common causes",
            "Relationship issues often contribute"
        ],
        "human_intervention": "REQUIRED: Persistent low libido should be evaluated by a healthcare provider to identify and treat underlying causes.",
        "symptoms": ["Reduced interest in sex", "Lack of sexual thoughts or fantasies", "Avoidance of sexual activity", "Distress about low desire"],
        "causes": ["Hormonal imbalances (low testosterone, estrogen)", "Stress and fatigue", "Depression and anxiety", "Medications (antidepressants, birth control)", "Relationship problems", "Chronic illness", "Menopause", "Pregnancy and postpartum", "Body image issues", "Past trauma"],
        "treatments": ["Hormone therapy", "Counseling or therapy", "Address relationship issues", "Lifestyle changes (exercise, sleep)", "Medication adjustments", "Treat underlying conditions", "Sex therapy"],
        "prevention": ["Maintain healthy relationships", "Manage stress", "Get adequate sleep", "Exercise regularly", "Open communication", "Address mental health"],
        "severity": "Can significantly impact relationships and quality of life"
    },
    
    # Sexual Health - Female
    "vaginal dryness": {
        "name": "Vaginal Dryness",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Lack of natural lubrication in the vagina, which can cause discomfort, pain during intercourse, and irritation.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be a sign of hormonal changes (menopause)",
            "Some medications can cause dryness",
            "Persistent dryness may indicate underlying conditions",
            "Can lead to painful intercourse and relationship issues"
        ],
        "human_intervention": "REQUIRED: Persistent vaginal dryness should be evaluated by a healthcare provider, especially if accompanied by other symptoms.",
        "symptoms": ["Dryness and irritation", "Pain during intercourse", "Burning sensation", "Itching", "Light bleeding during sex"],
        "causes": ["Menopause and hormonal changes", "Breastfeeding", "Medications (antihistamines, antidepressants)", "Stress and anxiety", "Insufficient foreplay", "Certain soaps or products", "Sjogren's syndrome", "Radiation therapy"],
        "treatments": ["Vaginal moisturizers", "Lubricants", "Hormone therapy (estrogen)", "Lifestyle changes", "Address underlying causes", "Avoid irritants"],
        "prevention": ["Stay hydrated", "Use gentle, unscented products", "Adequate foreplay", "Manage stress", "Regular sexual activity (helps maintain tissue health)"],
        "severity": "Can significantly impact sexual satisfaction and comfort"
    },
    "painful intercourse": {
        "name": "Painful Intercourse (Dyspareunia)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Persistent or recurrent pain during sexual intercourse. This can affect both men and women and has various causes.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can indicate underlying medical conditions",
            "Should not be ignored - treatment is available",
            "Can lead to avoidance of intimacy",
            "Early treatment prevents relationship problems"
        ],
        "human_intervention": "REQUIRED: Painful intercourse requires medical evaluation to identify and treat the underlying cause.",
        "symptoms": ["Pain during penetration", "Burning or stinging sensation", "Deep pain during intercourse", "Pain after intercourse", "Muscle spasms"],
        "causes": ["Vaginal dryness", "Infections (yeast, bacterial)", "Endometriosis", "Pelvic inflammatory disease", "Vaginismus", "Hormonal changes", "Scarring from surgery", "Allergies to products", "Psychological factors"],
        "treatments": ["Lubricants and moisturizers", "Treat infections", "Hormone therapy", "Physical therapy", "Counseling", "Medications", "Surgery (if needed)", "Address underlying conditions"],
        "prevention": ["Use adequate lubrication", "Gentle, gradual approach", "Address infections early", "Open communication with partner"],
        "severity": "Can significantly impact sexual satisfaction and relationships"
    },
    
    # STIs and Sexual Health
    "chlamydia": {
        "name": "Chlamydia",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A common sexually transmitted infection (STI) caused by bacteria. Often has no symptoms but can cause serious complications if untreated.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause infertility if untreated",
            "Often has no symptoms - regular testing is important",
            "Can be passed to newborns during childbirth",
            "Requires treatment of all sexual partners"
        ],
        "human_intervention": "REQUIRED: Chlamydia requires antibiotic treatment prescribed by a healthcare provider. All sexual partners must be treated.",
        "symptoms": ["Often no symptoms", "Painful urination", "Unusual discharge", "Pelvic pain (women)", "Testicular pain (men)", "Bleeding between periods"],
        "causes": ["Bacterial infection (Chlamydia trachomatis)", "Unprotected sexual contact", "Multiple sexual partners", "Young age (higher risk)"],
        "treatments": ["Antibiotics (azithromycin, doxycycline)", "Treatment of all sexual partners", "Abstinence during treatment", "Follow-up testing"],
        "prevention": ["Use condoms", "Limit sexual partners", "Regular STI testing", "Mutual monogamy", "Get tested before new relationships"],
        "severity": "Can cause serious complications including infertility if untreated"
    },
    "gonorrhea": {
        "name": "Gonorrhea",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A sexually transmitted infection caused by bacteria. Can affect genitals, rectum, and throat.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause infertility if untreated",
            "Some strains are antibiotic-resistant",
            "Can spread to other parts of the body",
            "Requires immediate treatment"
        ],
        "human_intervention": "REQUIRED: Gonorrhea requires immediate antibiotic treatment. All sexual partners must be notified and treated.",
        "symptoms": ["Often no symptoms", "Painful urination", "Unusual discharge", "Pelvic pain", "Sore throat (oral)", "Rectal pain or discharge"],
        "causes": ["Bacterial infection (Neisseria gonorrhoeae)", "Unprotected sexual contact", "Multiple sexual partners"],
        "treatments": ["Antibiotics (ceftriaxone, azithromycin)", "Treatment of all partners", "Follow-up testing", "Abstinence during treatment"],
        "prevention": ["Use condoms", "Regular STI testing", "Limit sexual partners", "Mutual monogamy"],
        "severity": "Can cause serious complications including infertility and systemic infection"
    },
    "genital herpes": {
        "name": "Genital Herpes",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A common sexually transmitted infection caused by the herpes simplex virus (HSV). Causes sores and blisters in the genital area.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Virus remains in body for life (but manageable)",
            "Can be transmitted even without visible sores",
            "Can be passed to newborns during childbirth",
            "Increases risk of HIV transmission"
        ],
        "human_intervention": "REQUIRED: Genital herpes requires medical evaluation and antiviral treatment. Pregnant women with herpes need special care.",
        "symptoms": ["Sores or blisters on genitals", "Pain or itching", "Flu-like symptoms (first outbreak)", "Recurrent outbreaks", "Often no symptoms between outbreaks"],
        "causes": ["Herpes simplex virus type 2 (HSV-2)", "Herpes simplex virus type 1 (HSV-1, less common)", "Unprotected sexual contact", "Skin-to-skin contact"],
        "treatments": ["Antiviral medications (acyclovir, valacyclovir)", "Pain relievers", "Sitz baths", "Keep area clean and dry", "Suppressive therapy (daily medication)"],
        "prevention": ["Use condoms (reduces but doesn't eliminate risk)", "Avoid sex during outbreaks", "Antiviral medication can reduce transmission", "Limit sexual partners", "Get tested"],
        "severity": "Chronic condition, manageable with treatment"
    },
    "hpv": {
        "name": "Human Papillomavirus (HPV)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "The most common sexually transmitted infection. Most people have no symptoms, but some types can cause genital warts or cancer.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Some types can cause cervical, anal, or throat cancer",
            "Vaccination is available and recommended",
            "Regular Pap smears are crucial for women",
            "Most infections clear on their own"
        ],
        "human_intervention": "REQUIRED: HPV requires medical monitoring. Women need regular Pap smears. Vaccination is recommended for prevention.",
        "symptoms": ["Usually no symptoms", "Genital warts (some types)", "Abnormal Pap smear (women)", "Often clears on its own"],
        "causes": ["Human papillomavirus", "Unprotected sexual contact", "Skin-to-skin contact", "Multiple sexual partners"],
        "treatments": ["No cure, but most clear on their own", "Treatment of warts (if present)", "Regular monitoring", "Vaccination (prevention)", "Cervical cancer screening"],
        "prevention": ["HPV vaccination (recommended for ages 9-26, up to 45)", "Use condoms (reduces risk)", "Limit sexual partners", "Regular Pap smears"],
        "severity": "Usually harmless, but some types can cause cancer"
    },
    
    # Embarrassing Symptoms
    "body odor": {
        "name": "Excessive Body Odor",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Unpleasant body odor that persists despite regular hygiene. This can be embarrassing and affect self-confidence and social interactions.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be a sign of underlying medical conditions",
            "Some medications can cause body odor",
            "Diet can significantly affect body odor",
            "Hormonal changes can contribute"
        ],
        "human_intervention": "REQUIRED: Persistent excessive body odor should be evaluated by a healthcare provider to rule out underlying conditions.",
        "symptoms": ["Strong, unpleasant odor", "Odor that persists after showering", "Social embarrassment", "Affects self-confidence"],
        "causes": ["Poor hygiene", "Excessive sweating (hyperhidrosis)", "Diet (spices, garlic, alcohol)", "Hormonal changes", "Medications", "Medical conditions (diabetes, liver disease)", "Stress and anxiety", "Bacterial overgrowth"],
        "treatments": ["Regular bathing with antibacterial soap", "Antiperspirants and deodorants", "Prescription-strength antiperspirants", "Botox injections (for excessive sweating)", "Dietary changes", "Treat underlying conditions", "Clothing choices (natural fibers)"],
        "prevention": ["Daily bathing", "Use antiperspirant/deodorant", "Wear clean clothes", "Shave or trim body hair", "Manage stress", "Healthy diet", "Stay hydrated"],
        "severity": "Usually not serious but can significantly impact quality of life"
    },
    "excessive sweating": {
        "name": "Excessive Sweating (Hyperhidrosis)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Abnormally excessive sweating that's not necessarily related to heat or exercise. Can affect underarms, palms, feet, or entire body.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be a sign of underlying medical conditions",
            "Can significantly impact daily life and confidence",
            "Treatment is available and effective",
            "Can lead to skin problems if not managed"
        ],
        "human_intervention": "REQUIRED: Excessive sweating should be evaluated by a healthcare provider to identify cause and appropriate treatment.",
        "symptoms": ["Excessive sweating beyond normal", "Sweating that soaks through clothes", "Sweating in cool temperatures", "Sweating without physical activity", "Social embarrassment"],
        "causes": ["Primary hyperhidrosis (unknown cause)", "Secondary hyperhidrosis (medical conditions)", "Anxiety and stress", "Hormonal changes", "Medications", "Obesity", "Diabetes", "Thyroid problems", "Menopause"],
        "treatments": ["Prescription antiperspirants", "Botox injections", "Iontophoresis", "Oral medications", "Surgery (in severe cases)", "Treat underlying conditions", "Lifestyle modifications"],
        "prevention": ["Manage stress and anxiety", "Maintain healthy weight", "Avoid triggers (spicy foods, caffeine)", "Wear breathable clothing", "Use absorbent materials"],
        "severity": "Can significantly impact quality of life and self-confidence"
    },
    "bad breath": {
        "name": "Bad Breath (Halitosis)",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Persistent unpleasant odor from the mouth. This is a common concern that can affect social interactions and self-confidence.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can indicate dental or medical problems",
            "Poor oral hygiene is the most common cause",
            "Some medical conditions can cause bad breath",
            "Can affect relationships and confidence"
        ],
        "human_intervention": "REQUIRED: Persistent bad breath should be evaluated by a dentist or healthcare provider to identify and treat the cause.",
        "symptoms": ["Unpleasant mouth odor", "Taste changes", "Dry mouth", "White coating on tongue"],
        "causes": ["Poor oral hygiene", "Gum disease", "Tooth decay", "Dry mouth", "Foods (garlic, onions)", "Tobacco use", "Medications", "Medical conditions (sinus infections, GERD)", "Bacteria on tongue"],
        "treatments": ["Proper oral hygiene (brushing, flossing)", "Tongue cleaning", "Mouthwash", "Treat dental problems", "Stay hydrated", "Treat underlying conditions", "Chew sugar-free gum"],
        "prevention": ["Brush teeth twice daily", "Floss daily", "Clean tongue", "Regular dental checkups", "Stay hydrated", "Avoid tobacco", "Limit odorous foods"],
        "severity": "Usually not serious but can significantly impact social interactions"
    },
    "incontinence": {
        "name": "Urinary Incontinence",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Loss of bladder control, ranging from occasional leakage to complete inability to control urination. This is a common condition that many people find embarrassing.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can significantly impact quality of life",
            "Can be a sign of underlying medical conditions",
            "Treatment is available and effective",
            "Don't suffer in silence - help is available"
        ],
        "human_intervention": "REQUIRED: Incontinence should be evaluated by a healthcare provider. Treatment is available and can significantly improve quality of life.",
        "symptoms": ["Urine leakage", "Inability to control urination", "Frequent urination", "Urgency", "Nocturia (nighttime urination)"],
        "causes": ["Weak pelvic floor muscles", "Pregnancy and childbirth", "Menopause", "Prostate problems (men)", "Neurological conditions", "Medications", "Obesity", "Chronic coughing", "Aging"],
        "treatments": ["Pelvic floor exercises (Kegels)", "Bladder training", "Lifestyle changes", "Medications", "Medical devices (pessary)", "Surgery (in severe cases)", "Treat underlying conditions"],
        "prevention": ["Pelvic floor exercises", "Maintain healthy weight", "Avoid constipation", "Limit bladder irritants (caffeine, alcohol)", "Don't smoke", "Stay active"],
        "severity": "Can significantly impact quality of life but is treatable"
    },
    "fecal incontinence": {
        "name": "Fecal Incontinence",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Inability to control bowel movements, leading to accidental leakage of stool. This is a very sensitive condition that many people find extremely embarrassing.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be a sign of serious medical conditions",
            "Can significantly impact quality of life",
            "Treatment is available - don't suffer alone",
            "Many people experience this - you're not alone"
        ],
        "human_intervention": "REQUIRED: Fecal incontinence requires medical evaluation to identify cause and appropriate treatment. This is a treatable condition.",
        "symptoms": ["Accidental stool leakage", "Inability to control bowel movements", "Urgency", "Diarrhea", "Constipation"],
        "causes": ["Muscle damage (childbirth, surgery)", "Nerve damage", "Diarrhea", "Constipation", "Rectal prolapse", "Neurological conditions", "Aging", "Medications"],
        "treatments": ["Dietary changes", "Bowel training", "Medications", "Pelvic floor exercises", "Biofeedback", "Surgery (in severe cases)", "Treat underlying conditions"],
        "prevention": ["Maintain healthy diet", "Stay hydrated", "Regular exercise", "Manage constipation/diarrhea", "Pelvic floor exercises"],
        "severity": "Can severely impact quality of life but is treatable"
    },
    
    # Mental Health - Comprehensive
    "bipolar disorder": {
        "name": "Bipolar Disorder",
        "type": "SpecificDisease",
        "category": "Mental Health",
        "description": "A mental health condition characterized by extreme mood swings, including emotional highs (mania or hypomania) and lows (depression).",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Requires professional treatment and management",
            "Can significantly impact relationships and daily life",
            "Medication compliance is crucial",
            "Support system is important"
        ],
        "human_intervention": "REQUIRED: Bipolar disorder requires professional mental health treatment, including medication and therapy.",
        "symptoms": ["Mood swings", "Manic episodes (high energy, impulsivity)", "Depressive episodes", "Changes in sleep", "Changes in behavior", "Difficulty concentrating"],
        "causes": ["Genetic factors", "Brain structure and function", "Environmental factors", "Stress", "Substance use"],
        "treatments": ["Mood stabilizers", "Antipsychotics", "Antidepressants (with mood stabilizers)", "Psychotherapy", "Lifestyle management", "Support groups"],
        "prevention": ["Early treatment", "Medication compliance", "Regular therapy", "Stress management", "Support system", "Avoid substance use"],
        "severity": "Serious condition requiring professional treatment"
    },
    "ptsd": {
        "name": "Post-Traumatic Stress Disorder (PTSD)",
        "type": "SpecificDisease",
        "category": "Mental Health",
        "description": "A mental health condition triggered by experiencing or witnessing a terrifying event. Symptoms may include flashbacks, nightmares, and severe anxiety.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can significantly impact daily life and relationships",
            "Professional treatment is essential",
            "Support from loved ones is crucial",
            "Recovery is possible with proper treatment"
        ],
        "human_intervention": "REQUIRED: PTSD requires professional mental health treatment, including therapy and possibly medication.",
        "symptoms": ["Flashbacks", "Nightmares", "Severe anxiety", "Avoidance of triggers", "Negative thoughts", "Hypervigilance", "Sleep problems", "Irritability"],
        "causes": ["Traumatic events", "Combat exposure", "Physical or sexual assault", "Accidents", "Natural disasters", "Witnessing trauma"],
        "treatments": ["Trauma-focused therapy (EMDR, CBT)", "Medications (antidepressants, anti-anxiety)", "Support groups", "Lifestyle management", "Stress reduction techniques"],
        "prevention": ["Early intervention after trauma", "Support system", "Professional help", "Self-care", "Avoid substance use"],
        "severity": "Serious condition requiring professional treatment"
    },
    "ocd": {
        "name": "Obsessive-Compulsive Disorder (OCD)",
        "type": "SpecificDisease",
        "category": "Mental Health",
        "description": "A mental health disorder characterized by unwanted, recurring thoughts (obsessions) and repetitive behaviors (compulsions) that interfere with daily life.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can significantly interfere with daily life",
            "Professional treatment is highly effective",
            "Don't try to manage alone",
            "Support from family is important"
        ],
        "human_intervention": "REQUIRED: OCD requires professional mental health treatment, typically including therapy (CBT/ERP) and possibly medication.",
        "symptoms": ["Obsessive thoughts", "Compulsive behaviors", "Anxiety", "Time-consuming rituals", "Distress", "Interference with daily activities"],
        "causes": ["Genetic factors", "Brain structure and function", "Environmental factors", "Stress", "Childhood trauma"],
        "treatments": ["Cognitive Behavioral Therapy (CBT)", "Exposure and Response Prevention (ERP)", "Medications (SSRIs)", "Support groups", "Lifestyle management"],
        "prevention": ["Early treatment", "Stress management", "Support system", "Professional help"],
        "severity": "Can significantly impact daily life but is treatable"
    },
    "eating disorder": {
        "name": "Eating Disorders",
        "type": "DiseaseClass",
        "category": "Mental Health",
        "description": "Serious mental health conditions characterized by abnormal eating habits that negatively affect physical and mental health. Includes anorexia, bulimia, and binge eating disorder.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be life-threatening",
            "Requires professional treatment",
            "Early intervention is crucial",
            "Support from family and friends is essential"
        ],
        "human_intervention": "REQUIRED: Eating disorders require immediate professional treatment, including medical, nutritional, and psychological care.",
        "symptoms": ["Extreme weight loss or gain", "Preoccupation with food and weight", "Distorted body image", "Restrictive eating", "Binge eating", "Purging behaviors", "Excessive exercise"],
        "causes": ["Genetic factors", "Psychological factors", "Social and cultural pressures", "Trauma", "Perfectionism", "Low self-esteem"],
        "treatments": ["Medical monitoring", "Nutritional counseling", "Psychotherapy", "Medications", "Support groups", "Hospitalization (severe cases)", "Family therapy"],
        "prevention": ["Promote positive body image", "Address mental health early", "Support system", "Professional help", "Education about healthy eating"],
        "severity": "Serious, potentially life-threatening conditions requiring professional treatment"
    },
    
    # More Diseases - Comprehensive List
    "lupus": {
        "name": "Lupus (Systemic Lupus Erythematosus)",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "An autoimmune disease where the immune system attacks healthy tissue, causing inflammation and damage to various body systems.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can affect multiple organ systems",
            "Requires ongoing medical management",
            "Flare-ups can be triggered by various factors",
            "Early diagnosis and treatment are important"
        ],
        "human_intervention": "REQUIRED: Lupus requires ongoing medical care and management by a rheumatologist or specialist.",
        "symptoms": ["Butterfly rash on face", "Joint pain and swelling", "Fatigue", "Fever", "Hair loss", "Sensitivity to sun", "Chest pain", "Kidney problems"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Environmental triggers", "Hormones", "Infections", "Medications"],
        "treatments": ["Anti-inflammatory medications", "Corticosteroids", "Immunosuppressants", "Antimalarial drugs", "Lifestyle modifications", "Sun protection", "Regular monitoring"],
        "prevention": ["Avoid sun exposure", "Manage stress", "Get adequate rest", "Regular medical care", "Medication compliance"],
        "severity": "Chronic condition requiring ongoing management"
    },
    "rheumatoid arthritis": {
        "name": "Rheumatoid Arthritis",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "An autoimmune disorder that causes chronic inflammation of the joints and can affect other body systems.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause permanent joint damage if untreated",
            "Early treatment is crucial",
            "Can affect organs beyond joints",
            "Requires ongoing management"
        ],
        "human_intervention": "REQUIRED: Rheumatoid arthritis requires medical evaluation and ongoing treatment by a rheumatologist.",
        "symptoms": ["Joint pain and swelling", "Morning stiffness", "Fatigue", "Fever", "Joint deformity (advanced)", "Loss of function"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Environmental factors", "Hormones", "Smoking"],
        "treatments": ["DMARDs (disease-modifying drugs)", "Biologics", "NSAIDs", "Corticosteroids", "Physical therapy", "Lifestyle modifications", "Surgery (severe cases)"],
        "prevention": ["Early treatment", "Medication compliance", "Regular exercise", "Maintain healthy weight", "Don't smoke"],
        "severity": "Chronic condition that can cause significant disability if untreated"
    },
    "crohn's disease": {
        "name": "Crohn's Disease",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A chronic inflammatory bowel disease that can affect any part of the digestive tract, causing inflammation, pain, and digestive problems.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause serious complications",
            "Requires ongoing medical management",
            "Can affect quality of life significantly",
            "Early treatment is important"
        ],
        "human_intervention": "REQUIRED: Crohn's disease requires medical evaluation and ongoing treatment by a gastroenterologist.",
        "symptoms": ["Abdominal pain", "Diarrhea", "Weight loss", "Fatigue", "Fever", "Blood in stool", "Mouth sores", "Anal fissures"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Immune system dysfunction", "Environmental factors", "Diet (controversial)"],
        "treatments": ["Anti-inflammatory medications", "Immunosuppressants", "Biologics", "Antibiotics", "Dietary modifications", "Surgery (in severe cases)", "Nutritional support"],
        "prevention": ["Manage stress", "Healthy diet", "Regular medical care", "Medication compliance", "Avoid smoking"],
        "severity": "Chronic condition requiring ongoing management"
    },
    "ulcerative colitis": {
        "name": "Ulcerative Colitis",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A chronic inflammatory bowel disease that causes inflammation and ulcers in the colon and rectum.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can increase risk of colon cancer",
            "Requires ongoing monitoring",
            "Can cause serious complications",
            "Early treatment is important"
        ],
        "human_intervention": "REQUIRED: Ulcerative colitis requires medical evaluation and ongoing treatment by a gastroenterologist.",
        "symptoms": ["Diarrhea with blood", "Abdominal pain", "Rectal bleeding", "Urgency to defecate", "Weight loss", "Fatigue", "Fever"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Immune system dysfunction", "Environmental factors"],
        "treatments": ["Anti-inflammatory medications", "Immunosuppressants", "Biologics", "Dietary modifications", "Surgery (in severe cases)", "Regular monitoring"],
        "prevention": ["Manage stress", "Regular medical care", "Medication compliance", "Colon cancer screening"],
        "severity": "Chronic condition requiring ongoing management"
    },
    "multiple sclerosis": {
        "name": "Multiple Sclerosis (MS)",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A chronic autoimmune disease that affects the central nervous system, causing damage to the myelin sheath that protects nerve fibers.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause significant disability",
            "Early treatment is crucial",
            "Requires ongoing medical management",
            "Symptoms vary widely"
        ],
        "human_intervention": "REQUIRED: Multiple sclerosis requires medical evaluation and ongoing treatment by a neurologist.",
        "symptoms": ["Numbness or weakness", "Vision problems", "Balance problems", "Fatigue", "Cognitive changes", "Bladder problems", "Mood changes"],
        "causes": ["Autoimmune disorder", "Genetic factors", "Environmental factors", "Viral infections (theory)", "Vitamin D deficiency (theory)"],
        "treatments": ["Disease-modifying therapies", "Corticosteroids (for relapses)", "Symptom management", "Physical therapy", "Occupational therapy", "Lifestyle modifications"],
        "prevention": ["Early treatment", "Medication compliance", "Regular exercise", "Manage stress", "Vitamin D"],
        "severity": "Chronic condition that can cause significant disability"
    },
    "parkinson's disease": {
        "name": "Parkinson's Disease",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A progressive neurological disorder that affects movement, caused by the loss of dopamine-producing cells in the brain.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Progressive condition requiring ongoing care",
            "Can significantly impact daily life",
            "Early treatment can help manage symptoms",
            "Support system is crucial"
        ],
        "human_intervention": "REQUIRED: Parkinson's disease requires medical evaluation and ongoing treatment by a neurologist.",
        "symptoms": ["Tremors", "Slowed movement", "Rigid muscles", "Balance problems", "Loss of automatic movements", "Speech changes", "Writing changes"],
        "causes": ["Loss of dopamine-producing cells", "Genetic factors (some cases)", "Environmental factors", "Age", "Unknown (most cases)"],
        "treatments": ["Levodopa", "Dopamine agonists", "MAO-B inhibitors", "Physical therapy", "Speech therapy", "Deep brain stimulation (advanced cases)", "Lifestyle modifications"],
        "prevention": ["Regular exercise", "Healthy diet", "Avoid toxins", "Early treatment"],
        "severity": "Progressive condition that can significantly impact quality of life"
    },
    "alzheimer's disease": {
        "name": "Alzheimer's Disease",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A progressive brain disorder that causes memory loss and cognitive decline, eventually affecting the ability to carry out daily activities.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Progressive and incurable",
            "Can significantly impact families",
            "Early diagnosis is important",
            "Support and care planning are crucial"
        ],
        "human_intervention": "REQUIRED: Alzheimer's disease requires medical evaluation and ongoing care. Family support and planning are essential.",
        "symptoms": ["Memory loss", "Confusion", "Difficulty with tasks", "Language problems", "Personality changes", "Disorientation", "Poor judgment"],
        "causes": ["Plaques and tangles in brain", "Genetic factors (some cases)", "Age", "Family history", "Cardiovascular disease", "Head trauma"],
        "treatments": ["Cholinesterase inhibitors", "Memantine", "Symptom management", "Supportive care", "Safety measures", "Family support"],
        "prevention": ["Regular exercise", "Healthy diet", "Mental stimulation", "Social engagement", "Manage cardiovascular health", "Avoid head trauma"],
        "severity": "Progressive, incurable condition requiring comprehensive care"
    },
    "thyroid disease": {
        "name": "Thyroid Disorders",
        "type": "DiseaseClass",
        "category": "Systemic/Chronic",
        "description": "Conditions affecting the thyroid gland, which regulates metabolism. Includes hypothyroidism (underactive) and hyperthyroidism (overactive).",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can affect many body systems",
            "Requires medical evaluation and treatment",
            "Untreated thyroid disease can cause serious complications",
            "Regular monitoring is important"
        ],
        "human_intervention": "REQUIRED: Thyroid disorders require medical evaluation and treatment. Regular monitoring of thyroid function is necessary.",
        "symptoms": ["Fatigue", "Weight changes", "Mood changes", "Hair loss", "Temperature sensitivity", "Heart rate changes", "Menstrual changes"],
        "causes": ["Autoimmune disorders", "Iodine deficiency", "Medications", "Radiation", "Surgery", "Pregnancy", "Genetic factors"],
        "treatments": ["Thyroid hormone replacement (hypothyroidism)", "Antithyroid medications (hyperthyroidism)", "Radioactive iodine", "Surgery (in some cases)", "Regular monitoring"],
        "prevention": ["Adequate iodine intake", "Regular checkups", "Early treatment", "Monitor during pregnancy"],
        "severity": "Can significantly impact health but is treatable"
    },
    "kidney disease": {
        "name": "Chronic Kidney Disease",
        "type": "DiseaseClass",
        "category": "Systemic/Chronic",
        "description": "Gradual loss of kidney function over time. Kidneys filter waste and excess fluid from blood.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can progress to kidney failure",
            "Early detection is crucial",
            "Requires ongoing monitoring",
            "Can affect many body systems"
        ],
        "human_intervention": "REQUIRED: Kidney disease requires medical evaluation and ongoing management. Advanced stages may require dialysis or transplant.",
        "symptoms": ["Fatigue", "Swelling", "Changes in urination", "Nausea", "Shortness of breath", "High blood pressure", "Anemia"],
        "causes": ["Diabetes", "High blood pressure", "Glomerulonephritis", "Polycystic kidney disease", "Kidney infections", "Medications", "Age"],
        "treatments": ["Treat underlying causes", "Blood pressure control", "Diabetes management", "Medications", "Dietary modifications", "Dialysis (advanced)", "Kidney transplant (advanced)"],
        "prevention": ["Control diabetes and blood pressure", "Healthy diet", "Regular exercise", "Avoid nephrotoxic medications", "Stay hydrated", "Regular checkups"],
        "severity": "Can progress to kidney failure requiring dialysis or transplant"
    },
    "liver disease": {
        "name": "Liver Disease",
        "type": "DiseaseClass",
        "category": "Systemic/Chronic",
        "description": "Various conditions that affect the liver, including hepatitis, cirrhosis, and fatty liver disease. The liver is essential for many bodily functions.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be life-threatening if untreated",
            "Early detection is important",
            "Alcohol and certain medications can damage liver",
            "Some forms are preventable"
        ],
        "human_intervention": "REQUIRED: Liver disease requires medical evaluation and treatment. Severe cases may require liver transplant.",
        "symptoms": ["Jaundice", "Fatigue", "Abdominal pain", "Swelling", "Nausea", "Dark urine", "Pale stools", "Itching"],
        "causes": ["Viral infections (hepatitis)", "Alcohol abuse", "Fatty liver disease", "Medications", "Autoimmune disorders", "Genetic factors", "Obesity"],
        "treatments": ["Treat underlying cause", "Medications", "Lifestyle changes", "Avoid alcohol", "Dietary modifications", "Liver transplant (severe cases)"],
        "prevention": ["Limit alcohol", "Vaccination (hepatitis)", "Healthy diet", "Maintain healthy weight", "Avoid sharing needles", "Safe sex"],
        "severity": "Can range from mild to life-threatening"
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A condition characterized by weak, brittle bones that are more prone to fractures. Often called 'silent disease' because bone loss occurs without symptoms.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Increases risk of fractures",
            "Can cause significant disability",
            "Prevention is important",
            "Early detection through bone density testing"
        ],
        "human_intervention": "REQUIRED: Osteoporosis requires medical evaluation and treatment to prevent fractures and maintain bone health.",
        "symptoms": ["Often no symptoms until fracture", "Back pain", "Loss of height", "Stooped posture", "Fractures from minor falls"],
        "causes": ["Aging", "Hormonal changes (menopause)", "Calcium and vitamin D deficiency", "Lack of exercise", "Smoking", "Excessive alcohol", "Medications", "Family history"],
        "treatments": ["Calcium and vitamin D supplements", "Bisphosphonates", "Hormone therapy", "Weight-bearing exercise", "Fall prevention", "Medications to build bone"],
        "prevention": ["Adequate calcium and vitamin D", "Regular weight-bearing exercise", "Don't smoke", "Limit alcohol", "Bone density testing", "Early treatment"],
        "severity": "Can significantly increase fracture risk and disability"
    },
    "gout": {
        "name": "Gout",
        "type": "SpecificDisease",
        "category": "Physical Health",
        "description": "A form of arthritis characterized by sudden, severe attacks of pain, swelling, and redness in joints, most commonly the big toe.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause severe pain",
            "Recurrent attacks can damage joints",
            "Can be associated with other health problems",
            "Treatment can prevent attacks"
        ],
        "human_intervention": "REQUIRED: Gout requires medical evaluation and treatment to manage attacks and prevent complications.",
        "symptoms": ["Sudden severe joint pain", "Swelling and redness", "Warmth in joint", "Limited range of motion", "Most common in big toe"],
        "causes": ["High uric acid levels", "Diet (purine-rich foods)", "Alcohol", "Obesity", "Medications", "Medical conditions", "Genetics"],
        "treatments": ["NSAIDs", "Colchicine", "Corticosteroids", "Medications to lower uric acid", "Lifestyle changes", "Dietary modifications"],
        "prevention": ["Limit purine-rich foods", "Limit alcohol", "Stay hydrated", "Maintain healthy weight", "Medications (if needed)"],
        "severity": "Can cause severe pain and joint damage if untreated"
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A condition characterized by widespread musculoskeletal pain, fatigue, sleep problems, and mood issues. The cause is not fully understood.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can significantly impact quality of life",
            "Requires comprehensive treatment approach",
            "Support and understanding are important",
            "Treatment can help manage symptoms"
        ],
        "human_intervention": "REQUIRED: Fibromyalgia requires medical evaluation and a comprehensive treatment approach including medications, therapy, and lifestyle changes.",
        "symptoms": ["Widespread pain", "Fatigue", "Sleep problems", "Cognitive problems ('fibro fog')", "Headaches", "Irritable bowel syndrome", "Depression and anxiety"],
        "causes": ["Unknown", "Genetic factors", "Physical or emotional trauma", "Infections", "Stress"],
        "treatments": ["Pain medications", "Antidepressants", "Anticonvulsants", "Physical therapy", "Exercise", "Stress management", "Sleep hygiene", "Cognitive behavioral therapy"],
        "prevention": ["Manage stress", "Regular exercise", "Good sleep hygiene", "Support system", "Early treatment"],
        "severity": "Chronic condition that can significantly impact daily life"
    },
    "chronic fatigue syndrome": {
        "name": "Chronic Fatigue Syndrome (ME/CFS)",
        "type": "SpecificDisease",
        "category": "Systemic/Chronic",
        "description": "A complex disorder characterized by extreme fatigue that doesn't improve with rest and may worsen with physical or mental activity.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be severely disabling",
            "Requires medical evaluation to rule out other causes",
            "Support and understanding are crucial",
            "Treatment focuses on symptom management"
        ],
        "human_intervention": "REQUIRED: Chronic fatigue syndrome requires medical evaluation to rule out other conditions and develop a management plan.",
        "symptoms": ["Severe fatigue", "Post-exertional malaise", "Sleep problems", "Cognitive problems", "Pain", "Dizziness", "Sore throat", "Swollen lymph nodes"],
        "causes": ["Unknown", "Viral infections (theory)", "Immune system problems", "Hormonal imbalances", "Stress"],
        "treatments": ["Symptom management", "Pacing activities", "Sleep management", "Pain management", "Cognitive behavioral therapy", "Graded exercise therapy", "Medications for symptoms"],
        "prevention": ["Early treatment", "Manage stress", "Support system", "Avoid overexertion"],
        "severity": "Can be severely disabling and impact all aspects of life"
    },
    
    # ========== ALCOHOL-RELATED HEALTH ISSUES ==========
    "alcoholism": {
        "name": "Alcohol Use Disorder (Alcoholism)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A medical condition characterized by an impaired ability to stop or control alcohol use despite adverse social, occupational, or health consequences. This is a serious but treatable condition.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause serious health problems including liver disease, heart disease, and cancer",
            "Withdrawal can be dangerous and should be medically supervised",
            "Treatment is available and recovery is possible",
            "Don't try to quit alone if you have severe dependence"
        ],
        "human_intervention": "REQUIRED: Alcohol use disorder requires professional treatment. Withdrawal should be medically supervised. Support groups and therapy are essential for recovery.",
        "symptoms": ["Inability to control drinking", "Drinking more than intended", "Spending excessive time drinking", "Cravings for alcohol", "Continuing despite problems", "Tolerance (needing more)", "Withdrawal symptoms when stopping"],
        "causes": ["Genetic factors", "Family history", "Mental health conditions", "Stress and trauma", "Social environment", "Early exposure", "Peer pressure"],
        "treatments": ["Detoxification (medical supervision)", "Rehabilitation programs", "Counseling and therapy", "Support groups (AA)", "Medications (naltrexone, acamprosate)", "Behavioral therapy", "Family therapy"],
        "prevention": ["Avoid binge drinking", "Set limits", "Avoid triggers", "Seek help early", "Address underlying mental health", "Build support system"],
        "severity": "Serious condition that can be life-threatening but is treatable"
    },
    "alcohol withdrawal": {
        "name": "Alcohol Withdrawal",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Symptoms that occur when someone who is dependent on alcohol suddenly stops or significantly reduces their alcohol intake. Can be dangerous and requires medical supervision.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Severe withdrawal can be life-threatening",
            "Requires medical supervision",
            "Delirium tremens (DTs) is a medical emergency",
            "Never try to quit severe alcohol dependence alone"
        ],
        "human_intervention": "REQUIRED: Alcohol withdrawal requires immediate medical supervision, especially for severe cases. Do not attempt to quit alone if you have severe dependence.",
        "symptoms": ["Anxiety and irritability", "Tremors", "Sweating", "Nausea and vomiting", "Insomnia", "Headache", "Rapid heart rate", "High blood pressure", "Confusion", "Seizures (severe)", "Hallucinations (severe)"],
        "causes": ["Sudden cessation of alcohol", "Reducing alcohol intake", "Alcohol dependence", "Long-term heavy drinking"],
        "treatments": ["Medical detoxification", "Benzodiazepines (to prevent seizures)", "IV fluids", "Vitamins (especially thiamine)", "Monitoring vital signs", "Hospitalization (severe cases)", "Gradual tapering"],
        "prevention": ["Seek medical help for detox", "Don't quit cold turkey if dependent", "Gradual reduction under supervision", "Address underlying alcohol use disorder"],
        "severity": "Can be life-threatening, requires immediate medical attention"
    },
    "alcoholic liver disease": {
        "name": "Alcoholic Liver Disease",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Liver damage caused by excessive alcohol consumption. Can progress from fatty liver to alcoholic hepatitis to cirrhosis.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can progress to cirrhosis and liver failure",
            "Early stages are reversible if alcohol is stopped",
            "Advanced stages may require liver transplant",
            "Complete abstinence is essential"
        ],
        "human_intervention": "REQUIRED: Alcoholic liver disease requires medical evaluation and treatment. Complete abstinence from alcohol is essential.",
        "symptoms": ["Fatigue", "Weakness", "Nausea", "Loss of appetite", "Abdominal pain", "Jaundice (yellowing)", "Swelling", "Confusion (advanced)", "Bleeding (advanced)"],
        "causes": ["Excessive alcohol consumption", "Long-term heavy drinking", "Genetic factors", "Malnutrition", "Hepatitis C (increases risk)"],
        "treatments": ["Complete alcohol abstinence", "Nutritional support", "Medications", "Liver transplant (severe cases)", "Treatment of complications", "Address alcohol use disorder"],
        "prevention": ["Limit or avoid alcohol", "Don't exceed recommended limits", "Seek help for alcohol problems", "Regular liver function tests if drinking"],
        "severity": "Can be life-threatening, but early stages are reversible"
    },
    "hangover": {
        "name": "Hangover",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Unpleasant physical and mental effects that occur after consuming excessive alcohol. Symptoms typically begin several hours after drinking stops.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Frequent hangovers may indicate alcohol misuse",
            "Can mask underlying health problems",
            "Drinking to relieve hangover symptoms is dangerous",
            "Severe or frequent hangovers should be evaluated"
        ],
        "human_intervention": "Usually self-limiting. Seek medical attention if symptoms are severe or if hangovers are frequent.",
        "symptoms": ["Headache", "Nausea and vomiting", "Fatigue", "Dizziness", "Sensitivity to light and sound", "Thirst", "Anxiety", "Irritability", "Poor concentration"],
        "causes": ["Excessive alcohol consumption", "Dehydration", "Alcohol metabolites", "Inflammation", "Sleep disruption", "Low blood sugar", "Congeners in alcohol"],
        "treatments": ["Rest and hydration", "Electrolyte solutions", "Pain relievers (with caution)", "Eat light meals", "Avoid more alcohol", "Time (symptoms resolve in 24 hours)"],
        "prevention": ["Drink in moderation", "Stay hydrated while drinking", "Eat before drinking", "Avoid sugary drinks", "Get adequate sleep", "Know your limits"],
        "severity": "Usually mild to moderate, self-limiting"
    },
    
    # ========== MORE SENSITIVE/EMBARRASSING BODY ISSUES ==========
    "hemorrhoids": {
        "name": "Hemorrhoids",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Swollen veins in the lower rectum or anus. This is a very common condition that many people find embarrassing to discuss, but it's extremely common and treatable.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause significant discomfort",
            "Bleeding should be evaluated by a doctor",
            "Can be confused with more serious conditions",
            "Treatment is available and effective"
        ],
        "human_intervention": "REQUIRED: If bleeding is present or symptoms are severe, see a healthcare provider. Many cases can be managed at home, but persistent symptoms need evaluation.",
        "symptoms": ["Rectal bleeding", "Itching or irritation", "Pain or discomfort", "Swelling", "Lump near anus", "Painful bowel movements"],
        "causes": ["Straining during bowel movements", "Chronic constipation or diarrhea", "Pregnancy", "Obesity", "Sitting for long periods", "Low-fiber diet", "Aging", "Heavy lifting"],
        "treatments": ["Fiber supplements", "Sitz baths", "Topical treatments (creams, ointments)", "Pain relievers", "Lifestyle changes", "Rubber band ligation", "Surgery (severe cases)"],
        "prevention": ["High-fiber diet", "Stay hydrated", "Exercise regularly", "Avoid straining", "Don't sit too long", "Go when you need to (don't delay)"],
        "severity": "Usually not serious but can be very uncomfortable"
    },
    "anal fissure": {
        "name": "Anal Fissure",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A small tear in the thin, moist tissue that lines the anus. This can cause significant pain and bleeding, and many people find it very embarrassing to discuss.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can cause severe pain",
            "Chronic fissures may require treatment",
            "Bleeding should be evaluated",
            "Don't suffer in silence - treatment is available"
        ],
        "human_intervention": "REQUIRED: Persistent or severe anal fissures should be evaluated by a healthcare provider. Treatment is available and effective.",
        "symptoms": ["Severe pain during bowel movements", "Pain after bowel movements", "Bright red blood on stool or toilet paper", "Visible tear in anal skin", "Itching or irritation"],
        "causes": ["Hard, large stools", "Chronic constipation", "Straining during bowel movements", "Diarrhea", "Childbirth", "Inflammatory bowel disease", "Anal intercourse"],
        "treatments": ["Fiber supplements", "Sitz baths", "Topical medications", "Pain relievers", "Stool softeners", "Botox injections (chronic)", "Surgery (severe cases)"],
        "prevention": ["High-fiber diet", "Stay hydrated", "Avoid straining", "Don't delay bowel movements", "Exercise regularly"],
        "severity": "Can be very painful but is treatable"
    },
    "flatulence": {
        "name": "Excessive Gas/Flatulence",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Excessive gas in the digestive system that is passed through the rectum. While normal, excessive gas can be embarrassing and uncomfortable.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Usually harmless but can indicate digestive issues",
            "Severe or persistent gas should be evaluated",
            "Can be a sign of food intolerances",
            "Don't be embarrassed - it's very common"
        ],
        "human_intervention": "Usually not serious. See a doctor if gas is severe, persistent, or accompanied by other symptoms.",
        "symptoms": ["Passing gas frequently", "Bloating", "Abdominal discomfort", "Belching", "Abdominal pain"],
        "causes": ["Swallowed air", "Food intolerances (lactose, gluten)", "High-fiber foods", "Beans and legumes", "Carbonated drinks", "Artificial sweeteners", "Digestive disorders", "Bacterial overgrowth"],
        "treatments": ["Dietary changes", "Identify trigger foods", "Over-the-counter gas medications", "Probiotics", "Digestive enzymes", "Address underlying conditions"],
        "prevention": ["Eat slowly", "Avoid trigger foods", "Limit carbonated drinks", "Chew food thoroughly", "Manage stress", "Exercise regularly"],
        "severity": "Usually not serious but can be embarrassing and uncomfortable"
    },
    "halitosis chronic": {
        "name": "Chronic Bad Breath (Halitosis)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "Persistent unpleasant odor from the mouth that doesn't improve with regular oral hygiene. This can significantly impact social interactions and self-confidence.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can indicate dental or medical problems",
            "Can significantly impact relationships and confidence",
            "May be a sign of underlying health conditions",
            "Treatment is available"
        ],
        "human_intervention": "REQUIRED: Persistent bad breath should be evaluated by a dentist or healthcare provider to identify and treat the cause.",
        "symptoms": ["Unpleasant mouth odor", "Taste changes", "Dry mouth", "White coating on tongue", "Social embarrassment"],
        "causes": ["Poor oral hygiene", "Gum disease", "Tooth decay", "Dry mouth", "Foods (garlic, onions)", "Tobacco use", "Medications", "Medical conditions (sinus infections, GERD, diabetes)", "Bacteria on tongue", "Tonsil stones"],
        "treatments": ["Proper oral hygiene (brushing, flossing)", "Tongue cleaning", "Mouthwash", "Treat dental problems", "Stay hydrated", "Treat underlying conditions", "Chew sugar-free gum", "Tonsil stone removal"],
        "prevention": ["Brush teeth twice daily", "Floss daily", "Clean tongue", "Regular dental checkups", "Stay hydrated", "Avoid tobacco", "Limit odorous foods", "Treat medical conditions"],
        "severity": "Usually not serious but can significantly impact quality of life"
    },
    "excessive burping": {
        "name": "Excessive Burping (Eructation)",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Frequent or excessive burping that can be embarrassing in social situations. Usually harmless but can indicate underlying digestive issues.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Usually harmless but can be embarrassing",
            "Can indicate digestive problems",
            "May be related to GERD or other conditions",
            "Persistent excessive burping should be evaluated"
        ],
        "human_intervention": "Usually not serious. See a doctor if burping is excessive, persistent, or accompanied by other symptoms.",
        "symptoms": ["Frequent burping", "Belching", "Abdominal discomfort", "Feeling of fullness", "Bloating"],
        "causes": ["Swallowed air", "Carbonated drinks", "Eating too quickly", "Talking while eating", "Chewing gum", "Smoking", "GERD", "Food intolerances", "Anxiety"],
        "treatments": ["Eat slowly", "Avoid carbonated drinks", "Don't chew gum", "Manage stress", "Treat underlying GERD", "Dietary changes", "Medications (if GERD)"],
        "prevention": ["Eat slowly", "Avoid carbonated drinks", "Don't talk while eating", "Limit gum chewing", "Manage stress", "Treat GERD"],
        "severity": "Usually not serious but can be embarrassing"
    },
    "excessive yawning": {
        "name": "Excessive Yawning",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Yawning more frequently than normal. While often harmless, it can be embarrassing in social situations and may indicate underlying health issues.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Usually harmless but can be embarrassing",
            "Can indicate sleep problems or other conditions",
            "May be related to medications",
            "Persistent excessive yawning should be evaluated"
        ],
        "human_intervention": "Usually not serious. See a doctor if yawning is excessive and persistent, especially if accompanied by other symptoms.",
        "symptoms": ["Frequent yawning", "Feeling tired", "Difficulty staying awake"],
        "causes": ["Fatigue and sleepiness", "Sleep disorders", "Medications", "Anxiety", "Boredom", "Brain cooling (theory)", "Neurological conditions (rare)"],
        "treatments": ["Get adequate sleep", "Treat sleep disorders", "Review medications", "Manage stress", "Address underlying conditions"],
        "prevention": ["Get 7-9 hours of sleep", "Maintain regular sleep schedule", "Treat sleep disorders", "Manage stress"],
        "severity": "Usually not serious but can indicate underlying issues"
    },
    "excessive saliva": {
        "name": "Excessive Saliva (Hypersalivation)",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Producing more saliva than normal. This can be embarrassing and uncomfortable, and may indicate underlying health conditions.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be embarrassing and uncomfortable",
            "May indicate underlying medical conditions",
            "Can affect speech and eating",
            "Treatment is available"
        ],
        "human_intervention": "REQUIRED: Persistent excessive saliva should be evaluated by a healthcare provider to identify and treat the cause.",
        "symptoms": ["Drooling", "Frequent swallowing", "Wet pillow (at night)", "Difficulty speaking", "Choking on saliva"],
        "causes": ["Pregnancy", "Medications", "Acid reflux", "Infections", "Neurological conditions", "Dental problems", "Allergies", "Tumors (rare)"],
        "treatments": ["Treat underlying cause", "Medications to reduce saliva", "Botox injections", "Speech therapy", "Dental treatment", "Surgery (severe cases)"],
        "prevention": ["Treat underlying conditions", "Review medications", "Manage acid reflux", "Good oral hygiene"],
        "severity": "Usually not serious but can be very uncomfortable and embarrassing"
    },
    "toenail fungus": {
        "name": "Toenail Fungus (Onychomycosis)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A fungal infection of the toenails that can cause discoloration, thickening, and crumbling of nails. Many people find this embarrassing and are reluctant to discuss it.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be difficult to treat",
            "Can spread to other nails",
            "May require long-term treatment",
            "Can cause permanent nail damage if untreated"
        ],
        "human_intervention": "REQUIRED: Toenail fungus should be evaluated by a healthcare provider. Treatment is available but may take several months.",
        "symptoms": ["Discolored nails (yellow, brown, white)", "Thickened nails", "Brittle or crumbly nails", "Distorted nail shape", "Foul odor", "Nail separation from bed"],
        "causes": ["Fungal infection", "Warm, moist environments", "Poor foot hygiene", "Walking barefoot in public places", "Tight shoes", "Nail injury", "Weakened immune system", "Diabetes"],
        "treatments": ["Antifungal medications (oral)", "Topical antifungal treatments", "Nail removal (severe cases)", "Laser treatment", "Home remedies (limited effectiveness)"],
        "prevention": ["Keep feet clean and dry", "Wear breathable shoes", "Don't share nail clippers", "Wear shoes in public places", "Change socks regularly", "Treat athlete's foot early"],
        "severity": "Usually not serious but can be persistent and embarrassing"
    },
    "jock itch": {
        "name": "Jock Itch (Tinea Cruris)",
        "type": "SpecificDisease",
        "category": "Sensitive Health",
        "description": "A fungal infection in the groin area that causes itching, redness, and rash. Many people find this embarrassing and are reluctant to discuss it.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be very uncomfortable and embarrassing",
            "Can spread if not treated",
            "May recur",
            "Treatment is available and effective"
        ],
        "human_intervention": "REQUIRED: Jock itch should be treated with antifungal medications. Over-the-counter treatments are available, but persistent cases may need prescription medication.",
        "symptoms": ["Itching in groin area", "Redness", "Rash", "Burning sensation", "Flaking or peeling skin", "Ring-shaped rash"],
        "causes": ["Fungal infection", "Warm, moist environment", "Tight clothing", "Sweating", "Sharing towels or clothing", "Athlete's foot (can spread)"],
        "treatments": ["Antifungal creams or powders", "Keep area clean and dry", "Wear loose clothing", "Prescription medications (if needed)", "Avoid irritants"],
        "prevention": ["Keep groin area clean and dry", "Wear loose, breathable clothing", "Change clothes after exercise", "Don't share towels", "Treat athlete's foot", "Use antifungal powder"],
        "severity": "Usually not serious but can be very uncomfortable and embarrassing"
    },
    "genital itching": {
        "name": "Genital Itching",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Itching in the genital area that can be very uncomfortable and embarrassing. Can have various causes including infections, skin conditions, or irritants.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can be very uncomfortable and embarrassing",
            "Can indicate infections or other conditions",
            "Should be evaluated if persistent",
            "Don't use harsh soaps or products"
        ],
        "human_intervention": "REQUIRED: Persistent genital itching should be evaluated by a healthcare provider to identify and treat the cause.",
        "symptoms": ["Itching in genital area", "Redness", "Irritation", "Discomfort", "Rash (sometimes)"],
        "causes": ["Yeast infections", "Bacterial infections", "STIs", "Skin conditions (eczema, psoriasis)", "Irritants (soaps, detergents)", "Allergies", "Hormonal changes", "Diabetes"],
        "treatments": ["Treat underlying cause", "Antifungal or antibiotic medications", "Avoid irritants", "Keep area clean and dry", "Wear breathable clothing", "Topical treatments"],
        "prevention": ["Good hygiene", "Avoid harsh soaps", "Wear breathable clothing", "Keep area dry", "Avoid irritants", "Treat infections early"],
        "severity": "Usually not serious but can be very uncomfortable and embarrassing"
    },
    "penile discharge": {
        "name": "Penile Discharge",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Any unusual discharge from the penis. This can be very concerning and embarrassing, and may indicate an infection or other condition that requires medical attention.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can indicate STIs or other infections",
            "Requires medical evaluation",
            "Don't ignore - early treatment is important",
            "Can be transmitted to partners"
        ],
        "human_intervention": "REQUIRED: Penile discharge requires immediate medical evaluation to identify the cause and provide appropriate treatment.",
        "symptoms": ["Discharge from penis", "Discharge may be clear, white, yellow, or green", "Pain or burning", "Itching", "Redness", "Swelling"],
        "causes": ["STIs (chlamydia, gonorrhea)", "UTIs", "Balanitis (inflammation)", "Yeast infection", "Bacterial infection", "Irritation"],
        "treatments": ["Antibiotics (if bacterial)", "Antifungals (if fungal)", "Treat underlying STI", "Good hygiene", "Avoid irritants"],
        "prevention": ["Use condoms", "Practice good hygiene", "Get tested for STIs", "Limit sexual partners", "Treat infections early"],
        "severity": "Requires medical evaluation - can indicate serious infections"
    },
    "vaginal odor": {
        "name": "Vaginal Odor",
        "type": "DiseaseClass",
        "category": "Sensitive Health",
        "description": "Unusual or strong odor from the vagina. This is a very common concern that many women find embarrassing, but it's important to address as it can indicate infections or other conditions.",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": [
            "Can indicate infections",
            "Can be very embarrassing",
            "Should be evaluated if persistent or strong",
            "Don't use douches or harsh products"
        ],
        "human_intervention": "REQUIRED: Persistent or strong vaginal odor should be evaluated by a healthcare provider to identify and treat the cause.",
        "symptoms": ["Unusual or strong odor", "May be fishy, musty, or foul", "Discharge (sometimes)", "Itching (sometimes)", "Irritation (sometimes)"],
        "causes": ["Bacterial vaginosis", "Yeast infections", "Trichomoniasis", "Poor hygiene", "Sweating", "Hormonal changes", "Foreign objects", "STIs"],
        "treatments": ["Treat underlying infection", "Antibiotics or antifungals", "Good hygiene", "Avoid douches", "Wear breathable clothing", "Probiotics"],
        "prevention": ["Good hygiene", "Wear breathable clothing", "Avoid douches", "Change out of wet clothes", "Practice safe sex", "Regular checkups"],
        "severity": "Usually not serious but can indicate infections that need treatment"
    }
}

def get_disease_info(disease_name: str) -> dict:
    """Get information about a disease by name (case-insensitive)."""
    disease_lower = disease_name.lower().strip()
    
    # Direct match
    if disease_lower in DISEASE_KNOWLEDGE_BASE:
        return DISEASE_KNOWLEDGE_BASE[disease_lower]
    
    # Partial match
    for key, value in DISEASE_KNOWLEDGE_BASE.items():
        if key in disease_lower or disease_lower in key:
            return value
    
    # Check for common variations
    variations = {
        "diabetes mellitus": "diabetes",
        "type 2 diabetes": "diabetes",
        "type 1 diabetes": "diabetes",
        "high blood pressure": "hypertension",
        "htn": "hypertension",
        "skin cancer": "melanoma",
        "lung cancer": "cancer",
        "breast cancer": "cancer",
        "heart disease": "cardiovascular disease",
        "cvd": "cardiovascular disease",
        "copd": "copd",
        "chronic obstructive pulmonary disease": "copd",
        "broken bone": "fracture",
        "bone fracture": "fracture",
        "broken bones": "fracture",
        "flu": "influenza",
        "the flu": "influenza",
        "tb": "tuberculosis",
        "hepatitis a": "hepatitis",
        "hepatitis b": "hepatitis",
        "hepatitis c": "hepatitis",
        "migraine headache": "migraine",
        "migraines": "migraine",
        "seizure disorder": "epilepsy",
        "seizures": "epilepsy",
        "brittle bones": "osteoporosis",
        "low bone density": "osteoporosis",
        "appendix inflammation": "appendicitis",
        "inflamed appendix": "appendicitis",
        "chronic bronchitis": "bronchitis",
        "acute bronchitis": "bronchitis",
        "stomach inflammation": "gastritis",
        "inflamed stomach": "gastritis",
        "major depressive disorder": "depression",
        "clinical depression": "depression",
        "anxiety disorder": "anxiety",
        "generalized anxiety": "anxiety",
        "panic disorder": "anxiety",
        "gerd": "acid reflux",
        "gastroesophageal reflux": "acid reflux",
        "ibs": "irritable bowel syndrome",
        "neck pain": "neck pain",
        "back pain": "back pain",
        "pink eye": "conjunctivitis",
        "urinary tract infection": "uti",
        "polycystic ovary syndrome": "pcos",
        "broken bone": "fracture",
        "broken bones": "fracture",
        # Sensitive health topics
        "ed": "erectile dysfunction",
        "impotence": "erectile dysfunction",
        "pe": "premature ejaculation",
        "low sex drive": "low libido",
        "no sex drive": "low libido",
        "dyspareunia": "painful intercourse",
        "painful sex": "painful intercourse",
        "std": "chlamydia",  # Will be handled by sensitive topics handler
        "genital warts": "hpv",
        "halitosis": "bad breath",
        "hyperhidrosis": "excessive sweating",
        "urinary incontinence": "incontinence",
        "bowel incontinence": "fecal incontinence",
        # Mental health
        "bipolar": "bipolar disorder",
        "manic depression": "bipolar disorder",
        "post traumatic stress": "ptsd",
        "obsessive compulsive": "ocd",
        "anorexia": "eating disorder",
        "bulimia": "eating disorder",
        "binge eating": "eating disorder",
        # Additional diseases
        "sle": "lupus",
        "systemic lupus": "lupus",
        "ra": "rheumatoid arthritis",
        "crohns": "crohn's disease",
        "ulcerative colitis": "ulcerative colitis",
        "ms": "multiple sclerosis",
        "parkinsons": "parkinson's disease",
        "alzheimers": "alzheimer's disease",
        "dementia": "alzheimer's disease",
        "underactive thyroid": "thyroid disease",
        "overactive thyroid": "thyroid disease",
        "hypothyroidism": "thyroid disease",
        "hyperthyroidism": "thyroid disease",
        "chronic kidney": "kidney disease",
        "ckd": "kidney disease",
        "liver problem": "liver disease",
        "brittle bones": "osteoporosis",
        "low bone density": "osteoporosis",
        "gouty arthritis": "gout",
        "fibromyalgia": "fibromyalgia",
        "cfs": "chronic fatigue syndrome",
        "me/cfs": "chronic fatigue syndrome",
        "myalgic encephalomyelitis": "chronic fatigue syndrome",
        # Alcohol-related
        "alcohol use disorder": "alcoholism",
        "alcohol addiction": "alcoholism",
        "drinking problem": "alcoholism",
        "alcohol abuse": "alcoholism",
        "detox": "alcohol withdrawal",
        "quitting alcohol": "alcohol withdrawal",
        "stopping drinking": "alcohol withdrawal",
        "alcoholic liver": "alcoholic liver disease",
        "liver damage from alcohol": "alcoholic liver disease",
        "hungover": "hangover",
        "after drinking": "hangover",
        # More sensitive issues
        "piles": "hemorrhoids",
        "anal bleeding": "hemorrhoids",
        "rectal bleeding": "hemorrhoids",
        "anal tear": "anal fissure",
        "painful poop": "anal fissure",
        "painful bowel": "anal fissure",
        "gas": "flatulence",
        "farting": "flatulence",
        "passing gas": "flatulence",
        "gassy": "flatulence",
        "burping": "excessive burping",
        "belching": "excessive burping",
        "burp a lot": "excessive burping",
        "nail fungus": "toenail fungus",
        "fungal nail": "toenail fungus",
        "yellow nails": "toenail fungus",
        "thick toenails": "toenail fungus",
        "groin rash": "jock itch",
        "itchy groin": "jock itch",
        "tinea cruris": "jock itch",
        "private area itching": "genital itching",
        "itchy down there": "genital itching",
        "vaginal itching": "genital itching",
        "penile itching": "genital itching",
        "discharge from penis": "penile discharge",
        "penis discharge": "penile discharge",
        "smell down there": "vaginal odor",
        "bad smell": "vaginal odor",
        "fishy smell": "vaginal odor",
        "unusual odor": "vaginal odor",
        "bone break": "fracture",
        "viral fever": "fever",
        "high fever": "fever",
        "sore throat": "sore throat",
        "throat pain": "sore throat",
        "strep throat": "tonsillitis",
        "hay fever": "allergic rhinitis",
        "seasonal allergies": "allergic rhinitis",
        "food poisoning": "food poisoning",
        "stomach bug": "food poisoning",
        "stomach flu": "food poisoning",
        "heartburn": "acid reflux",
        "gerd": "acid reflux",
        "stomach ulcer": "stomach ulcer",
        "peptic ulcer": "stomach ulcer",
        "ulcer": "stomach ulcer",
        "acne": "acne",
        "pimples": "acne",
        "zits": "acne",
        "atopic dermatitis": "eczema",
        "skin rash": "eczema",
        "psoriasis": "psoriasis",
        "overweight": "obesity",
        "low iron": "anemia",
        "iron deficiency": "anemia",
        "kidney stone": "kidney stones",
        "renal calculi": "kidney stones",
        "dengue fever": "dengue",
        "breakbone fever": "dengue",
        "malaria": "malaria",
        "typhoid fever": "typhoid",
        "coronavirus": "covid-19",
        "sars-cov-2": "covid-19",
        "sleep problems": "insomnia",
        "can't sleep": "insomnia",
        "sleeplessness": "insomnia",
        "glaucoma": "glaucoma",
        "cataract": "cataract",
        "cataracts": "cataract",
        "pink eye": "conjunctivitis",
        "eye infection": "conjunctivitis",
        "bladder infection": "uti",
        "urinary infection": "uti"
    }
    
    for variation, base_key in variations.items():
        if variation in disease_lower:
            if base_key in DISEASE_KNOWLEDGE_BASE:
                return DISEASE_KNOWLEDGE_BASE[base_key]
    
    # Return generic info if not found
    return {
        "name": disease_name.title(),
        "type": "Disease",
        "category": "Unknown",
        "description": "Medical condition requiring professional diagnosis and treatment.",
        "symptoms": ["Consult a healthcare professional for specific symptoms"],
        "causes": ["Multiple factors may contribute"],
        "treatments": ["Consult a healthcare professional for appropriate treatment"],
        "prevention": ["Regular health checkups", "Healthy lifestyle"],
        "severity": "Unknown - requires medical evaluation",
        "disclaimer": "This information is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.",
        "warnings": ["This condition requires professional medical evaluation and diagnosis"],
        "human_intervention": "REQUIRED: Consult with a healthcare professional for proper diagnosis and treatment."
    }

def search_diseases(query: str) -> list:
    """Search for diseases matching a query."""
    query_lower = query.lower()
    results = []
    
    for key, value in DISEASE_KNOWLEDGE_BASE.items():
        if query_lower in key or query_lower in value["name"].lower():
            results.append(value)
    
    return results

def get_all_diseases() -> list:
    """Get all diseases in the knowledge base."""
    return list(DISEASE_KNOWLEDGE_BASE.values())


