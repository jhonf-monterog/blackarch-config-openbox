# Contributing

To say that something fails, open an issue in the repository where it fails, with what you did, what you expected and
the lines with *FAILED* of the log (its path is at the end of each installation or update).

To propose a change:

1. Fork the repository and make the change in a branch. Each commit does one thing, and its message says what and why.
2. Test it. `lint.sh` checks how it is made, and `test.sh` installs everything in a container; both need Docker. With
   `SRC`, they use the clones of the repositories that are in that directory, and not the ones on GitHub:

   ```bash
   $ git clone https://github.com/jhonf-monterog/blackarch-bootstrap.git
   $ cd blackarch-bootstrap/tests
   $ SRC=../.. ./lint.sh
   $ SRC=../.. ./test.sh
   ```

3. Open a pull request. GitHub runs the same tests, and `main` only takes what passes them.

What the tests ask for: everything in English, no program of more than 200 lines, each one says at its beginning what it
does, and ShellCheck and Ruff find nothing. A change that fixes a failure brings the check that finds it.
