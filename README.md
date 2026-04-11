# langgraph-micro-project-1
# Project Structure
langgraph-micro-project-1/
│
├── graph/
│   ├── state.py
│   ├── nodes/
│   │   ├── ingestion.py
│   │   ├── agent.py
│   │   ├── validation.py
│   │   └── output.py
│   ├── graph_builder.py
│   └── edges.py
│
├── api/
│   └── server.py
│
├── tests/
│   ├── test_agent.py
│   ├── test_validation.py
│   └── test_graph.py
│
├── README.md
└── architecture.png


curl -X POST "http://127.0.0.1:8000/run" \
  -H "Content-Type: application/json" \
  -d '{
        "messages": [
          {"role": "user", "content": "validate this message"}
        ],
        "session_id": "test-session-1"
      }'

