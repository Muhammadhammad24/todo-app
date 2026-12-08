ERROR LIST :
ERROR 1 : Python Version 
 
python 3.7 is unavailable on the Ubuntu  26.04 Github Actions runner. Because of this , the setup-python step fails before the perfect dependencies are installed and the test can run.


CI ko green karne ke liye 7 bugs theek kiye:
1. Python version: ci.yml mein "3.7" tha. 3.7 GitHub ke ubuntu-latest
runner par nahi milta, setup-python fail hota tha. Ab "3.11".
2. numpy: numpy==1.16.0 ka Python 3.11 ke liye build nahi hai
(metadata-generation-failed). Ab numpy==1.26.4.
3. Test import: tests/test_todo.py line 3 mein "from todo_app.core" tha,
folder ka naam "todo" hai. Ab "from todo.core import TodoList".
4. Function naam: tests "mark_done()" bulate thay, core.py mein asal naam
"complete_task()" hai. Ab har jagah complete_task.
5. Cache key: "venv-${{ runner.os }}" kabhi nahi badalti thi, is liye
requirements.txt badalne par bhi purana venv wapas aata tha.
6. Install skip: "if: cache-hit != 'true'" ki wajah se cache milte hi
install skip ho jata tha, green tick jhoot bolta tha.
7. Koi check nahi tha ke installed packages = requirements.txt.
Asal fix (5 + 6 + 7):
- "Cache venv" step aur "if:" hataya, .venv band.
- setup-python mein cache: pip + cache-dependency-path: requirements.txt.
- Har dafa pip install -r requirements.txt.
- Check step: pip freeze vs requirements.txt, mismatch par ::error aur exit.
- Matrix: Python 3.11 aur 3.12 dono par test.