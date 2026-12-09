# CS2520 - Student Performance Analysis System

### Group name: Tuple of Four

**Members:**
- Aidan Naka
- Elijah Chan
- Grecia Mendoza Cadena
- Juan Byeon

## How to Run

1. From this folder, setup proj environment w `python -m venv .venv`.
2. On Windows, install dependencies w
`.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
3. start the dashboard with `.\.venv\Scripts\python.exe -m streamlit run app.py`.

The dashboard can use the included Math & Portuguese CSVs from our UCI dataset OR it can use an uploaded CSV that follows that same UCI-format.

For our targerts, G1 and G2 are earlier period exam grades. G3 is the final grade, after. All of them use a 0-20 scale.

Now, going into our different tabs, the **Overview** tab shows grade avgs, passing rate, and pass/fail counts. Passing means G3 is 10 or higher and failing mean G3 is 0 to 9.

**Rankings** show each student row in a  selected subject, math or portuguese, ordered by their G3 score.

The **Charts** tab shows avg grades
by period & also the final G3 grade distribution.

On the **Compare** tab, we're able to group students by school, specific study time, or whether they recieve extra school support. It then also shows a table which includes: group size, their avg G3, pass rate.

The **sidebar** has got all the filters. You can filters by school, whether they pass/fail, weekly study time, absences,
if they have past class failures, if they got extra school support, and how their grade changed from G1 to G3.

## Data source

The data used was for this project is the "Student Performance" dataset. It is from the UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/320/student-performance

