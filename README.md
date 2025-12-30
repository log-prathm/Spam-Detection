# To run

Open two command prompts

Make a python venv for safety. It should have fastapi and pydantic installed

install frontend dependencies using->

`npm install`

This reads package.json and downloads all required libraries into a node_modules folder.

---

To run backend: (On one of cmd)

`npm run dev`

To run frontend:

`uvicorn main:app --reload`

Both should be on for proper functioning.