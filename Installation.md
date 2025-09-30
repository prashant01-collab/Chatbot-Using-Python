Step 1: Create and Activate Virtual Environment (optional but recommended) ->
python -m venv .venv
     it should appear:
    # Windows:
    .\.venv\Scripts\activate
    # Linux/macOS:
    source .venv/bin/activate

Step 2: Install Required Python Packages ->
        pip install -r requirements.txt

Step 3: Install spaCy English Language Model (required by ChatterBot) ->
        python -m spacy download en_core_web_sm
           (You only need to do this once per environment.)

step 4: install if necessary this file(optional) ->
       pip install pyyaml

Step 5: Run the Flask App ->
       python app.py
-------------------------------------------------------------------------------------------------------------------------------------------------

step 6(optional): if u want to share ur project or live to someone try this:
        ngrok http 5000 (run this with step 5 in new terminal)
           https://arthrodic-conservable-corinne.ngrok-free.dev (lastly share this link to others)