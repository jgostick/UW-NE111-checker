# UW NE 111 Checker

Reusable grading engine and student-facing Streamlit app for UW NE 111
assignments.

## Student installation

Git is not required for archive installation. Choose the instructions for your computer:

<details open>
<summary><strong>Windows — Anaconda Prompt</strong></summary>

Open **Anaconda Prompt** from the Start menu, then run:

```console
python -m pip install "https://github.com/jgostick/UW-NE111-checker/archive/refs/heads/main.zip"
```

</details>

<details>
<summary><strong>macOS — Terminal</strong></summary>

Open **Terminal**, then run:

```console
python3 -m pip install "https://github.com/jgostick/UW-NE111-checker/archive/refs/heads/main.zip"
```

</details>

## Using the checker

For each work session, launch the required assignment (`A1` through `A10`).
Use these commands rather than a bare `ne111-checker` command: they always use
the same Python installation that installed the checker.

<details open>
<summary><strong>Windows</strong></summary>

```console
python -m ne111_checker A3
```

</details>

<details>
<summary><strong>macOS</strong></summary>

```console
python3 -m ne111_checker A3
```

</details>

The checker opens in a browser. Click **Browse…** to open your computer's
standard file dialog, select your saved assignment file, and click **Open**.
Use `A1.ipynb` through `A5.ipynb`
for the notebook assignments, and `A<N>.py` for the function-based assignments.
You can launch the checker from any folder. Select a question tab and press
its **Run** button.

The checker remembers the selected file for the session and rereads it each
time you run a question. Save your changes in your editor before running
again; you do not need to select the file again after each edit.

Starting with Assignment 6, submit a Python file instead of a notebook. For
example, save `A6.py` with top-level definitions named `A6Q1` through `A6Q6`,
then run `python -m ne111_checker A6` (`python3` on macOS) and select that file
using **Browse…**.
Use the signatures in the handout and return each result from the function.
Keep your own test calls inside an `if __name__ == "__main__":` block.
Notebook cell tags and the variable `answer` are not required in `.py` files.

Notebook assignments use tagged code cells. Put `# A1Q3` through `# A5Q3` (using the
applicable assignment and question ID) on the first nonblank line of the answer cell, then
assign the result to `answer`. The handout specifies the input-variable names;
the checker injects a fresh set of inputs and reruns the tagged cell for every
case. Cells tagged `# setup` run before each answer cell. Notebook outputs and
metadata are not executed. For A5 file-writing questions, complete the file
operation and assign `None` to `answer`. Each case gets fresh input files in a
temporary working directory; the checker does not change files beside your notebook.

If the file is named `A3.ipynb` and the command is run from the same directory, it
is selected automatically. A path can also be supplied explicitly; use
`python3` rather than `python` on macOS:

```console
python -m ne111_checker A3 --submission path/to/A3.ipynb
```

To stop the Streamlit server, return to the terminal where you launched it and
press `Ctrl+C`. On Windows, `Ctrl+Break` (or `Ctrl+Fn+Pause` on some laptops) is
an alternative if `Ctrl+C` is intercepted by the terminal.

## Updating

When instructed to update the checker, run the appropriate command:

<details open>
<summary><strong>Windows</strong></summary>

```console
python -m pip install --upgrade "https://github.com/jgostick/UW-NE111-checker/archive/refs/heads/main.zip"
```

</details>

<details>
<summary><strong>macOS</strong></summary>

```console
python3 -m pip install --upgrade "https://github.com/jgostick/UW-NE111-checker/archive/refs/heads/main.zip"
```

</details>

## Alternative: uvx

If you use [uv](https://docs.astral.sh/uv/getting-started/installation/), no
Conda environment or separate checker installation is required. Run the checker
directly from GitHub:

```console
uvx --python 3.12 --from "git+https://github.com/jgostick/UW-NE111-checker.git@main" ne111-checker A3
```

uv creates and caches an isolated environment automatically. To force it to
check GitHub for an updated version, add `--refresh`:

```console
uvx --refresh --python 3.12 --from "git+https://github.com/jgostick/UW-NE111-checker.git@main" ne111-checker A3
```

## Ubuntu / Linux with uv

From this repository's folder, uv installs the dependencies and starts Streamlit:

```console
uv run ne111-checker A6
```

Replace `A6` with the required assignment. To run without a checkout, use the
`uvx` command above. Open `http://localhost:8501` if the browser does not open.

**Browse…** uses Zenity on GNOME/Ubuntu and KDialog on KDE when available,
with Tkinter as a fallback. Python environments created by uv do not always
include Tkinter, so the Linux picker does not require it when a desktop dialog
tool is installed. On Ubuntu, install Zenity if it is missing:

```console
sudo apt install zenity
```

macOS uses its built-in file dialog; Windows uses Tkinter's native file dialog.
The selected file is reread after each saved edit on all platforms. If a desktop
dialog is unavailable (for example, over SSH), enter the file's full path in the
app's fallback field or supply `--submission /full/path/to/A6.py` at launch.

## Development

Create a local environment from the repository:

```console
conda env create --file environment.yml
conda activate ne111
pytest
python -m ne111_checker A1 --submission path/to/A1.ipynb
```

Alternatively, with uv:

```console
uv run --extra dev pytest
uv run ne111-checker A1 --submission path/to/A1.ipynb
```

## Architecture

- `models.py` defines assignments, questions, cases, and structured results.
- `checks.py` contains composable checks for values, exceptions, syntax,
  generated files, NumPy arrays, and returned object attributes.
- `runner.py` is a pure in-process executor with no Streamlit dependency.
- `worker.py` loads and tests a submission in a temporary working directory.
- `isolated.py` manages child processes and enforces timeouts.
- `student_app.py` renders any registered assignment specification.
- `assignments/` contains public test specifications.

The child process protects the Streamlit app from ordinary crashes, import
failures, and infinite loops. It is not a security sandbox: deliberately hostile
submissions require operating-system or container isolation.

Private marker cases live in the separate `UW-NE111-marker` package, which uses
this package's execution engine and result model.
