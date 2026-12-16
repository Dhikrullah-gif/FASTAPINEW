from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_anonymizer import AnonymizerEngine
text_to_anonymize = "His name is Mr. Shuaib Dhikrullah Kehinde and his phone number is 903-770-7669 his email address is dhikrullahkehinde@gmail.com and his ID is 244341"
analyzer = AnalyzerEngine()
analyzer_results = analyzer.analyze(text= text_to_anonymize, entities=["PHONE_NUMBER", "PERSON", "EMAIL_ADDRESS", "ID"], language='en')
print(analyzer_results)

for result in analyzer_results:
    print(text_to_anonymize[result.start:result.end], result.entity_type)

id_pattern = Pattern(name= "id_pattern", regex="\\d{6}", score=0.5)
id_recognizer = PatternRecognizer(
    supported_entity="ID", patterns=[id_pattern]
)

analyzer.registry.add_recognizer(id_recognizer)

anonymizer = AnonymizerEngine()
anonymized_results = anonymizer.anonymize(
    text=text_to_anonymize,
    analyzer_results=analyzer_results
)
print(f"text: {anonymized_results.text}")



