# Moteur 0.5.0 (archive)

Copie figée de `surya/moteur.py` et `surya/referentiel.json` au commit `2e4ed70` (version 0.5.0 de l'outil).

- Règles : version 1.2 du 27/10/2026 de la méthode SURYA, avec les accords d'équipe appliqués en 0.5.0.
- Usage : tests de non-régression qui comparent le moteur à l'Excel de calcul de la méthode
  (`reference/outil_aide_test_methode.xlsx`, `tests/test_excel.py`, `tests/fuzz_excel.py`). Cet Excel est construit
  sur les règles V1-2 ; la V3 du 20/12/2026 est un tableau de règles, sans onglets de calcul.
- L'application utilise `surya/moteur.py` (règles V3) depuis la version 0.6.0.

Ne pas modifier ces fichiers. Les saisies enregistrées en 0.5.0 sont converties à l'ouverture par
`surya/migration.py`.
