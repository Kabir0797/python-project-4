# Object-oriented academic records

**Python · 4 of 5**  ·  [All five projects](https://github.com/Kabir0796/Python-mini-project)  ·  [Source code](student_oop_system.py)  ·  [Tests](test_cli.py)  ·  [Previous](https://github.com/Kabir0796/python-project-3)  ·  [Next](https://github.com/Kabir0796/python-project-5)

Track subject marks and attendance in separate classes, save the records to three CSV files and rebuild each student's report when the program restarts.

## Run locally

Use Python 3 with the standard library. From the repository root, run the following commands. The original ZIP can stay closed.

```sh
python student_oop_system.py
```

## Try it

1. Choose **1** to add a fictional student with roll number `101`.
2. Choose **5** and enter `101`, subject code `CS101`, title `Python`, marks `85` and attendance `90`.
3. Choose **6** and enter `101`. The file `report_101.txt` should show grade **A** and **90%** attendance.
4. Choose **9** to save and exit. Restart and choose **2** to look up the same roll number.

`AcademicSystem` manages the register. Each `Student` delegates marks to `Examination` and attendance to `AttendanceRecord`. The three files are `students.csv`, `marks.csv` and `attendance.csv`.

## Run the tests

```sh
python -m unittest -v
```

The tests run the menu in a temporary folder with fictional inputs. Tested with Python 3.12.
