# Data Service

## Map of the Service

### api
Directory contains how the api server is working. This will contain all the POST's and GET's of FastAPI server running in this container\

### cleaners
Directory containing the low-level code in Python for processing task. Thats the very base level of the processing. remove imageturn to image etc.

### configs
This stores the configuration of the documents which mean we can set-up a configuration workflow for specific template

### procesors
This orchestrates the entire preprocessing. For PDF preprocessing it will read the cofigs checking the configuration for specific templayte preprocess the document and save results into database

### db.py
File that will be responsible for database configuration

### main.py
Fast API entry point to serve this service via rest api
