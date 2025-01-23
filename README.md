**SpinSci Setup Guide**
==========================

### Introduction

This guide provides step-by-step instructions for setting up the SpinSci application. Please follow these instructions carefully to ensure a successful setup on your machine.

### Prerequisites

* **Docker Installation**: Ensure that Docker is installed on your system. If not, please install it before proceeding.
* **Environment Variables**: Set the following environment variables in the `.env` file:
	+ `GROQ_API_KEY`
	+ `DEEPGRAM_API_KEY`

### Setup Steps

1. **Extract the ZIP Folder**: Extract the contents of the ZIP folder to a directory on your system.
2. **Navigate to the Root Directory**: Open a terminal and navigate to the root directory of the extracted folder.
3. **Verify Docker Installation**: Confirm that Docker is installed on your system. If not, please install it before proceeding.
4. **Set Environment Variables**: Verify that the `GROQ_API_KEY` and `DEEPGRAM_API_KEY` environment variables are set in the `.env` file.
5. **Build the Docker Image**: Run the following command to build the Docker image:
	* `sudo docker compose up --build`
6. **Access the Application**: Open a web browser and navigate to `http://0.0.0.0:8501/` to access the SpinSci application.

### Application Usage

The SpinSci application is designed to:
* Take a media file as input
* Transcribe the media file
* Generate an encounter note and evaluation form