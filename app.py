from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    html = "<h1>Todo App</h1>"

    html += """
    <form method='POST' action='/add'>
        <input type='text' name='task'>
        <button type='submit'>Add Task</button>
    </form>
    """

    for i, task in enumerate(tasks):
        html += f"{task} <a href='/delete/{i}'>Delete</a><br>"

    return html


@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect('/')


@app.route('/delete/<int:index>')
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
    return redirect('/')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)