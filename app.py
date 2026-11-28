from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    connection = sqlite3.connect("tasks.db")
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    connection = get_db_connection()

    tasks = connection.execute("SELECT * FROM tasks").fetchall()

    connection.close()

    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():

    task = request.form["task"]

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO tasks (task) VALUES (?)",
        (task,)
    )

    connection.commit()

    connection.close()

    return redirect("/")

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()

    connection.close()

    return redirect("/")

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):
    connection = get_db_connection()

    connection.execute(
        """
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 1 THEN 0
            ELSE 1
        END
        WHERE id = ?
        """,
        (task_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)