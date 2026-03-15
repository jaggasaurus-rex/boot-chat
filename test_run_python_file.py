from functions.run_python_file import run_python_file

print(
    run_python_file("calculator", "main.py"),"\n","---- Next Test ----", "\n",
    run_python_file("calculator", "main.py", ["3 + 5"]),"\n", "---- Next Test ----", "\n",
    run_python_file("calculator", "tests.py"),"\n", "---- Next Test ----", "\n",
    run_python_file("calculator", "../main.py"),"\n", "---- Next Test ----", "\n",
    run_python_file("calculator", "nonexistent.py"),"\n", "---- Next Test ----", "\n",
    run_python_file("calculator", "lorem.txt"),
)