Dev Manager is an application that utilizes RestAPI or the command line to allow devs to make tasks or notes.

## Setup Locally

Dev Manager can be ran locally by running cli.py:

```bash
python cli.py 
```

To interface with tasks:

```bash
python cli.py task 
```

To interface with notes:

```bash
python cli.py note 
```

### Arguments

add: Adds task/note

list: Lists all tasks/notes

complete --id {id}: Completes task with given id

delete --id {id}: Deletes task with given id

search --tag {@tag}: Searches all notes with given tag

A tag is @*tag* 

## Setup w/ Docker

Run docker build:

```bash
docker build -t devmanager .
```

Run docker run:

```bash
docker run -p 8000:8000 devmanager
```

Then go to http://localhost:8000/

Docs found at http://localhost:8000/docs


