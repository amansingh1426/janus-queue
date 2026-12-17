# Verification

Use `python -m unittest discover -s tests -v` for recovery, concurrency and a seeded 2,000-step reference comparison. Run `python benchmark.py` to report median microseconds per operation over five runs. These are in-memory measurements, excluding HTTP and persistence.

Build using `docker build -t janus .`. Run `docker run -p 127.0.0.1:8000:8000 -v janus-data:/data janus`. Insert a task, restart with the same volume and check the dashboard. Keep the unauthenticated demo local. Future work includes coordinated multi-instance writes.
