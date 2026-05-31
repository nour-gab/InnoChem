
.PHONY: install train rag dev test demo

install:
	pip install -r backend/requirements.txt
	cd frontend && npm install

train:
	python -m backend.scripts.train_models

rag:
	python -m backend.scripts.build_rag_index

dev:
	uvicorn backend.api.main:app --reload --port 8000 &
	cd frontend && npm run dev

test:
	pytest backend/tests/ -v

demo:
	python -m backend.scripts.train_models
	python -m backend.scripts.build_rag_index
	uvicorn backend.api.main:app --reload --port 8000
