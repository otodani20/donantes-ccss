import json, sys, os
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open('data.json', encoding='utf-8'))
titles = [x['t'] for x in d]

def ref(k):
    if k[0].isdigit():
        m = [i for i, t in enumerate(titles) if t.startswith(k + ' ')]
    else:
        m = [i for i, t in enumerate(titles) if t == k]
    if len(m) != 1:
        raise SystemExit('No encontrado: ' + k)
    return m[0]

# Cuestionario F01BS-03 (pag. 101 del PDF), en el orden del formulario
Q = [
 ('El día de hoy', [
  ('¿Ha comido en las últimas 3 horas?', ['4.3'], 'NO'),
  ('¿El día de hoy se siente enfermo?', ['4.5', 'INFECCIÓN (SIGNOS, SÍNTOMAS GENERALES O DIAGNÓSTICO DE)'], 'SI'),
  ('¿Se siente cansado(a) / agotado(a)?', ['4.7'], 'SI'),
  ('¿Está tomando algún medicamento? ¿Cuáles?', ['MEDICAMENTOS'], 'SI'),
 ]),
 ('En los últimos 3 días', [
  ('¿Ha trabajado de noche/madrugada?', ['4.7', '4.6'], 'SI'),
  ('¿Ha tomado licor?', ['ALCOHOLISMO E INGESTA OCASIONAL/RECREATIVA/SOCIAL DE ALCOHOL'], 'SI'),
  ('¿Ha tomado Aspirina®/Tabcin®/otro?', ['MEDICAMENTOS'], 'SI'),
 ]),
 ('En los últimos 15 días', [
  ('¿Ha tenido Gripe/Asma/Alergias?', ['GRIPE / CATARRO', 'ASMA', 'ALERGIAS', 'INFLUENZA'], 'SI'),
  ('¿Ha tenido COVID o un contacto?', ['CORONAVIRUS (SARS-CoV-2, COVID-19)'], 'SI'),
  ('¿Ha tomado antibióticos?', ['ANTIBIÓTICOS'], 'SI'),
  ('¿Ha tenido procedimientos dentales?', ['TRATAMIENTOS DENTALES'], 'SI'),
 ]),
 ('En el último mes', [
  ('¿Le han vacunado?', ['VACUNAS'], 'SI'),
  ('¿Ha tenido Dengue/Zika o contacto?', ['DENGUE', 'ENFERMEDADES INFECTOCONTAGIOSAS'], 'SI'),
 ]),
 ('En los últimos 6 meses', [
  ('¿Donó sangre?', ['5.2'], 'SI'),
  ('¿Ha tenido una nueva pareja sexual?', ['CONDUCTAS Y PRÁCTICAS SEXUALES'], 'SI'),
  ('¿Ha salido del país?', ['VIAJES AL EXTRANJERO O PERSONAS EXTRANJERAS VISITANDO EL PAÍS', 'MALARIA (PALUDISMO)'], 'SI'),
  ('¿Tatuajes/Aretes/Modificaciones?', ['TATUAJES (TATTOOS)', 'PIERCING CORPORAL (Aretes o perforaciones corporales)', 'ESTÉTICA, TRATAMIENTOS'], 'SI'),
  ('¿Ha tenido un Embarazo o Aborto?', ['EMBARAZO', 'ABORTO'], 'SI'),
  ('¿Ha consumido drogas ilegales?', ['DROGAS (Uso recreativo o abusivo)'], 'SI'),
  ('¿Ha sido mordido(a) por un animal?', ['MORDEDURAS DE ANIMALES', 'RABIA'], 'SI'),
  ('¿Tuvo endoscopia / colonoscopia?', ['ENDOSCOPIAS'], 'SI'),
  ('¿Punción accidental con agujas?', ['EXPOSICIÓN ACCIDENTAL A SANGRE O A INSTRUMENTOS CONTAMINADOS CON ESTA'], 'SI'),
  ('¿Fue recluido(a) en centro penal?', ['CENTROS PENITENCIARIOS (Personas recluidas en)'], 'SI'),
  ('¿Fue internado(a) en psiquiatría?', ['PSIQUIATRÍA', 'TRASTORNOS MENTALES'], 'SI'),
  ('¿Ha tenido con frecuencia Fiebre, Diarrea, Pérdida de peso, Adenopatías?', ['FIEBRE (CUADRO FEBRIL)', 'DIARREA', 'HIV / VIH (VIRUS DE INMUNODEFICIENCIA HUMANA)'], 'SI'),
 ]),
 ('En algún momento de su vida ha tenido', [
  ('¿Presión alta? / ¿Presión baja?', ['PRESIÓN ARTERIAL'], 'SI'),
  ('¿Tuberculosis?', ['TUBERCULOSIS'], 'SI'),
  ('¿Paludismo (Malaria)?', ['MALARIA (PALUDISMO)'], 'SI'),
  ('¿Enfermedad de Chagas?', ['CHAGAS (Enfermedad de Chagas, Trypanosoma cruzi)'], 'SI'),
  ('¿Hemorragias o Anemia?', ['ANEMIA', 'ENFERMEDADES HEMATOLÓGICAS', 'COAGULOPATÍAS CONGÉNITAS'], 'SI'),
  ('¿Epilepsia o Convulsiones?', ['EPILEPSIA', 'CONVULSIONES'], 'SI'),
  ('¿Alcoholismo?', ['ALCOHOLISMO E INGESTA OCASIONAL/RECREATIVA/SOCIAL DE ALCOHOL'], 'SI'),
  ('¿Diabetes? (Insulina / Pastillas)', ['DIABETES MELLITUS', 'DIABETES INSÍPIDA'], 'SI'),
  ('¿Cirugías?', ['CIRUGIAS'], 'SI'),
  ('¿Hepatitis o Ictericia luego de los 11 años?', ['HEPATITIS', 'ICTERICIA'], 'SI'),
  ('¿Un Trasplante o Injerto?', ['TRASPLANTES', 'INJERTOS, IMPLANTES Y TRASPLANTES'], 'SI'),
  ('¿Quimio o Radioterapia?', ['CÁNCER / CARCINOMAS / NEOPLASIAS /TUMORES'], 'SI'),
  ('¿Cáncer / Tumor / Quistes?', ['CÁNCER / CARCINOMAS / NEOPLASIAS /TUMORES', 'MELANOMA'], 'SI'),
  ('¿Infecciones de transmisión sexual? (VIH, Sífilis, Gonorrea, Clamidia u otra)', ['ENFERMEDADES DE TRANSMISIÓN SEXUAL (ETS)', 'HIV / VIH (VIRUS DE INMUNODEFICIENCIA HUMANA)', 'GONORREA', 'CLAMIDIA'], 'SI'),
  ('¿Transfusiones de sangre?', ['TRANSFUSIONES SANGUÍNEAS'], 'SI'),
  ('¿Alguna enfermedad cardiaca, respiratoria, inmunológica, de la piel u otra?', ['ENFERMEDAD CARDIOVASCULAR', 'ENFERMEDADES RESPIRATORIAS', 'ENFERMEDADES AUTOINMUNES', 'DERMATITIS'], 'SI'),
 ]),
 ('En caso de mujeres', [
  ('¿Está en período menstrual?', ['MENSTRUACIÓN'], 'SI'),
  ('¿Está en período de lactancia?', ['LACTANCIA MATERNA'], 'SI'),
 ]),
 ('Relaciones sexuales en los últimos 6 meses', [
  ('¿Con personas desconocidas, parejas múltiples y que no son su pareja regular o formal?', ['CONDUCTAS Y PRÁCTICAS SEXUALES'], 'SI'),
  ('¿Bajo condiciones que no recuerda bien (drogas, alcohol o inconsciencia)?', ['CONDUCTAS Y PRÁCTICAS SEXUALES'], 'SI'),
  ('¿Relaciones sexuales a cambio de dinero o drogas?', ['CONDUCTAS Y PRÁCTICAS SEXUALES'], 'SI'),
  ('¿Con una pareja diagnosticada con VIH, Hepatitis B o C u otras ITS?', ['CONDUCTAS Y PRÁCTICAS SEXUALES', 'HEPATITIS', 'HIV / VIH (VIRUS DE INMUNODEFICIENCIA HUMANA)'], 'SI'),
  ('¿Con una persona hemodializada, transfundida, trasplantada o en tratamiento con derivados de la sangre?', ['CONDUCTAS Y PRÁCTICAS SEXUALES'], 'SI'),
 ]),
]
quiz = [[sec, [[q, [ref(k) for k in ks], alert] for q, ks, alert in items]] for sec, items in Q]

# sinónimos: palabra (sin tildes) -> títulos
SYN = {
 'aspirina': ['MEDICAMENTOS'], 'tabcin': ['MEDICAMENTOS'], 'ibuprofeno': ['MEDICAMENTOS'], 'aines': ['MEDICAMENTOS'],
 'acetaminofen': ['MEDICAMENTOS'], 'isotretinoina': ['MEDICAMENTOS', 'ACNÉ'], 'roacutan': ['MEDICAMENTOS', 'ACNÉ'],
 'finasteride': ['MEDICAMENTOS'], 'warfarina': ['ANTICOAGULANTES', 'MEDICAMENTOS'], 'medicamento': ['MEDICAMENTOS'],
 'pastilla': ['MEDICAMENTOS'], 'antibiotico': ['ANTIBIÓTICOS'], 'penicilina': ['ANTIBIÓTICOS', 'MEDICAMENTOS'],
 'hemoglobina': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)', 'ANEMIA'], 'hb': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'],
 'hto': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'], 'hematocrito': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'],
 'plaquetas': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'], 'leucocitos': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'],
 'hemograma': ['HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'],
 'presion': ['PRESIÓN ARTERIAL'], 'hipertension': ['PRESIÓN ARTERIAL'], 'hipertenso': ['PRESIÓN ARTERIAL'], 'pa': ['PRESIÓN ARTERIAL'],
 'pulso': ['FRECUENCIA CARDIACA (PULSO)'], 'fc': ['FRECUENCIA CARDIACA (PULSO)'], 'temperatura': ['TEMPERATURA CORPORAL'],
 'saturacion': ['OXIMETRÍA (Saturación de Oxígeno)'], 'oximetria': ['OXIMETRÍA (Saturación de Oxígeno)'],
 'tatuaje': ['TATUAJES (TATTOOS)'], 'tattoo': ['TATUAJES (TATTOOS)'], 'microblading': ['TATUAJES (TATTOOS)', 'ESTÉTICA, TRATAMIENTOS'],
 'arete': ['PIERCING CORPORAL (Aretes o perforaciones corporales)'], 'piercing': ['PIERCING CORPORAL (Aretes o perforaciones corporales)'],
 'botox': ['ESTÉTICA, TRATAMIENTOS'], 'relleno': ['ESTÉTICA, TRATAMIENTOS'],
 'covid': ['CORONAVIRUS (SARS-CoV-2, COVID-19)'], 'vacuna': ['VACUNAS'], 'gripe': ['GRIPE / CATARRO', 'INFLUENZA'],
 'embarazo': ['EMBARAZO'], 'parto': ['EMBARAZO'], 'cesarea': ['EMBARAZO', 'CIRUGIAS'], 'lactancia': ['LACTANCIA MATERNA'],
 'regla': ['MENSTRUACIÓN'], 'menstruacion': ['MENSTRUACIÓN'], 'cirugia': ['CIRUGIAS'], 'operacion': ['CIRUGIAS'],
 'dientes': ['TRATAMIENTOS DENTALES'], 'dental': ['TRATAMIENTOS DENTALES'], 'muela': ['TRATAMIENTOS DENTALES'], 'extraccion': ['TRATAMIENTOS DENTALES'],
 'viaje': ['VIAJES AL EXTRANJERO O PERSONAS EXTRANJERAS VISITANDO EL PAÍS'], 'extranjero': ['VIAJES AL EXTRANJERO O PERSONAS EXTRANJERAS VISITANDO EL PAÍS', '4.2'],
 'alcohol': ['ALCOHOLISMO E INGESTA OCASIONAL/RECREATIVA/SOCIAL DE ALCOHOL'], 'licor': ['ALCOHOLISMO E INGESTA OCASIONAL/RECREATIVA/SOCIAL DE ALCOHOL'],
 'cerveza': ['ALCOHOLISMO E INGESTA OCASIONAL/RECREATIVA/SOCIAL DE ALCOHOL'], 'droga': ['DROGAS (Uso recreativo o abusivo)'],
 'marihuana': ['DROGAS (Uso recreativo o abusivo)'], 'fumado': ['TABAQUISMO (FUMADO DE TABACO) Y VAPEO'], 'vapeo': ['TABAQUISMO (FUMADO DE TABACO) Y VAPEO'],
 'sexual': ['CONDUCTAS Y PRÁCTICAS SEXUALES', 'ENFERMEDADES DE TRANSMISIÓN SEXUAL (ETS)'], 'hsh': ['CONDUCTAS Y PRÁCTICAS SEXUALES'],
 'sifilis': ['ENFERMEDADES DE TRANSMISIÓN SEXUAL (ETS)'], 'vih': ['HIV / VIH (VIRUS DE INMUNODEFICIENCIA HUMANA)'],
 'edad': ['4.1'], 'anos': ['4.1'], 'peso': ['4.4'], 'estatura': ['4.4'], 'volemia': ['4.4'], 'talla': ['4.4'],
 'comida': ['4.3'], 'ayuno': ['4.3'], 'comer': ['4.3'], 'desayuno': ['4.3'], 'cedula': ['4.2'], 'documento': ['4.2'], 'licencia': ['4.2'],
 'dimex': ['4.2'], 'pasaporte': ['4.2'], 'ejercicio': ['4.6'], 'deporte': ['4.6', 'FRECUENCIA CARDIACA (PULSO)'], 'trabajo': ['4.6'],
 'noche': ['4.7'], 'desvelo': ['4.7'], 'dormir': ['4.7'], 'intervalo': ['5.2'], 'donacion': ['5.2'], 'semanas': ['5.2'],
 'aferesis': ['5.2'], 'plasma': ['5.2'], 'frecuencia': ['5.2', 'FRECUENCIA CARDIACA (PULSO)'],
 'hepatitis': ['HEPATITIS'], 'diabetes': ['DIABETES MELLITUS'], 'insulina': ['DIABETES MELLITUS'], 'tiroides': ['TIROIDES'],
 'levotiroxina': ['TIROIDES', 'MEDICAMENTOS'], 'cancer': ['CÁNCER / CARCINOMAS / NEOPLASIAS /TUMORES'], 'tumor': ['CÁNCER / CARCINOMAS / NEOPLASIAS /TUMORES'],
 'infarto': ['INFARTO AL MIOCARDIO'], 'derrame': ['ACCIDENTE VASCULAR CEREBRAL (AVC)'], 'acv': ['ACCIDENTE VASCULAR CEREBRAL (AVC)'],
 'mordedura': ['MORDEDURAS DE ANIMALES'], 'perro': ['MORDEDURAS DE ANIMALES'], 'gato': ['MORDEDURAS DE ANIMALES'],
 'pinchazo': ['EXPOSICIÓN ACCIDENTAL A SANGRE O A INSTRUMENTOS CONTAMINADOS CON ESTA'], 'aguja': ['EXPOSICIÓN ACCIDENTAL A SANGRE O A INSTRUMENTOS CONTAMINADOS CON ESTA'],
 'carcel': ['CENTROS PENITENCIARIOS (Personas recluidas en)'], 'dengue': ['DENGUE'], 'zika': ['DENGUE', 'ENFERMEDADES INFECTOCONTAGIOSAS'],
 'chikungunya': ['DENGUE', 'ENFERMEDADES INFECTOCONTAGIOSAS'], 'malaria': ['MALARIA (PALUDISMO)'], 'transfusion': ['TRANSFUSIONES SANGUÍNEAS'],
 'endoscopia': ['ENDOSCOPIAS'], 'colonoscopia': ['ENDOSCOPIAS'], 'fractura': ['FRACTURA ÓSEA'], 'asma': ['ASMA'], 'alergia': ['ALERGIAS'],
 'antialergico': ['ALERGIAS', 'MEDICAMENTOS'], 'loratadina': ['ALERGIAS', 'MEDICAMENTOS'], 'acne': ['ACNÉ'], 'aborto': ['ABORTO'],
 'legrado': ['ABORTO'], 'fiebre': ['FIEBRE (CUADRO FEBRIL)', 'TEMPERATURA CORPORAL'], 'diarrea': ['DIARREA'],
 'psiquiatria': ['PSIQUIATRÍA'], 'depresion': ['TRASTORNOS MENTALES', 'MEDICAMENTOS'], 'ansiedad': ['TRASTORNOS MENTALES', 'MEDICAMENTOS'],
 'acupuntura': ['ACUPUNTURA Y PUNCIÓN SECA'], 'herpes': ['HERPES'], 'anemia': ['ANEMIA', 'HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)'],
 'hierro': ['ANEMIA', 'MEDICAMENTOS'], 'apto': ['6.3'], 'diferir': ['6.3'], 'rechazo': ['6.3'],
}
for k in ['losartan','enalapril','atenolol','amlodipina','propranolol','hidroclorotiazida','captopril','valsartan','irbesartan','carvedilol','nifedipina']:
    SYN[k] = ['PRESIÓN ARTERIAL', 'MEDICAMENTOS']
for k in ['metformina','glibenclamida','sitagliptina','empagliflozina']:
    SYN[k] = ['DIABETES MELLITUS', 'MEDICAMENTOS']
for k in ['omeprazol','ranitidina','esomeprazol','pantoprazol','antiacido']:
    SYN[k] = ['MEDICAMENTOS', 'ACIDEZ GÁSTRICA / INDIGESTIÓN']
for k in ['atorvastatina','simvastatina','rosuvastatina','colesterol','estatina']:
    SYN[k] = ['COLESTEROL ELEVADO (HIPERCOLESTEROLEMIA)', 'MEDICAMENTOS']
for k in ['sertralina','fluoxetina','escitalopram','clonazepam','alprazolam','antidepresivo']:
    SYN[k] = ['MEDICAMENTOS', 'TRASTORNOS MENTALES']
for k in ['naproxeno','diclofenaco','meloxicam','ketorolaco','clopidogrel','prednisona','corticoide','esteroide','dutasteride','minoxidil','anticonceptivo','hormonas','testosterona']:
    SYN[k] = ['MEDICAMENTOS']
V = ['VIAJES AL EXTRANJERO O PERSONAS EXTRANJERAS VISITANDO EL PAÍS', 'MALARIA (PALUDISMO)']
for k in ['viajo', 'viajar', 'viajes', 'salio', 'pais', 'paises', 'panama', 'nicaragua', 'colombia', 'mexico', 'usa', 'estados', 'europa', 'africa', 'peru', 'brasil', 'venezuela', 'guatemala', 'honduras']:
    SYN[k] = V
for k, v in {'operado': ['CIRUGIAS'], 'opero': ['CIRUGIAS'], 'vacunado': ['VACUNAS'], 'vacuno': ['VACUNAS'], 'embarazada': ['EMBARAZO'],
             'tomo': ['MEDICAMENTOS'], 'resfrio': ['RESFRIADO COMÚN', 'GRIPE / CATARRO'], 'tos': ['GRIPE / CATARRO', 'ENFERMEDADES RESPIRATORIAS'],
             'hipotiroidismo': ['TIROIDES'], 'hipertiroidismo': ['TIROIDES'], 'migrana': ['MIGRAÑA'], 'gastritis': ['ENFERMEDADES GASTROINTESTINALES', 'ACIDEZ GÁSTRICA / INDIGESTIÓN'],
             'sangrado': ['ENFERMEDADES HEMATOLÓGICAS', 'COAGULOPATÍAS CONGÉNITAS'], 'convulsion': ['CONVULSIONES', 'EPILEPSIA'], 'desmayo': ['4.5', 'CONVULSIONES']}.items():
    SYN[k] = v
syn = {}
for k, ts in SYN.items():
    syn[k] = [ref(t) for t in ts]

import unicodedata, re as _re
TABS = {'5.1', 'HEMOGRAMA (VALORES DE REFERENCIA PARA DONANTES)', 'MEDICAMENTOS', 'VACUNAS'}
pj = json.load(open('pages.json', encoding='utf-8'))
for k in TABS:
    d[ref(k)]['tb'] = 1
PG = {n: t for n, t in pj['pages'].items() if int(n) in set(pj['tab'])}
js = 'window.PG=' + json.dumps(PG, ensure_ascii=False) + ';\n'
js += 'window.DATA=' + json.dumps(d, ensure_ascii=False) + ';\nwindow.QUIZ=' + json.dumps(quiz, ensure_ascii=False) + ';\nwindow.SYN=' + json.dumps(syn, ensure_ascii=False) + ';\n'
open('app/data.js', 'w', encoding='utf-8').write(js)
print('ok', len(d), 'secciones,', sum(len(s[1]) for s in quiz), 'preguntas,', len(syn), 'sinónimos,', round(len(js.encode()) / 1e3), 'KB')
