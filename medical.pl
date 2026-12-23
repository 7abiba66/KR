% ---------- Medical Advisor (First-Order Logic in Prolog) ----------
% Facts:  symptom(patient, fever).
% Rules:  diagnosis(P, measles) :- symptom(P, fever), symptom(P, rash), ...
:- dynamic symptom/2.

% Knowledge base: IF all these symptoms THEN this disease
diagnosis(P, measles)         :- symptom(P, fever), symptom(P, rash), symptom(P, cough).
diagnosis(P, chickenpox)      :- symptom(P, fever), symptom(P, rash), symptom(P, itching).
diagnosis(P, flu)             :- symptom(P, fever), symptom(P, cough), symptom(P, body_ache).
diagnosis(P, common_cold)     :- symptom(P, sore_throat), symptom(P, runny_nose).
diagnosis(P, allergy)         :- symptom(P, sneezing), symptom(P, itching).
diagnosis(P, migraine)        :- symptom(P, headache), symptom(P, nausea).
diagnosis(P, food_poisoning)  :- symptom(P, vomiting), symptom(P, diarrhea).

% Symptoms shown in the GUI
known_symptom(fever).      known_symptom(cough).      known_symptom(rash).
known_symptom(itching).    known_symptom(body_ache).  known_symptom(sore_throat).
known_symptom(runny_nose). known_symptom(sneezing).   known_symptom(headache).
known_symptom(nausea).     known_symptom(vomiting).   known_symptom(diarrhea).

% Used by the GUI
reset         :- retractall(symptom(_, _)).
add(S)        :- assertz(symptom(patient, S)).
diagnose(Ds)  :- findall(D, diagnosis(patient, D), Ds).
