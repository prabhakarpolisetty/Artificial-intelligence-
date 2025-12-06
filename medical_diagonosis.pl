symptom(fever,flu).
symptom(cough,flu).
symptom(headach,flu).
symptom(sneezing,cold).
symptom(sneezing_nose,cold).
symptom(score_thoart,cold).
 diagnose_disease:-
    write('Enter symptom: '), read(S1),
    write('Enter another symptom: '), read(S2),
    symptom(S1, Disease),
    symptom(S2, Disease),
    write('You may have: '),
    write(Disease), nl.

