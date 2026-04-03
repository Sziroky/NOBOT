# Configuration Driven Inteligent OCR and RPA System  - CoDrInORS??
## Overview:

I want you to present a Inteligent Data Insert System.\
The following code is an Portfolio Demonstration of a microservice system that can:

1. Data Service\
*Service for Inteligent data processing and injection*

2. OCR Service\
*Service for data extraction using classical OCR and Next Gen OCR (LLM Based)* 

3. RPA Service\
*Service for the web bot with possibility to use the User account.*

4. Log Service\
*Service for system monitoring*

In the heart of the system lays sqlite database, which is used as a data storage and file manager for unstructured data.\

## The Problem:

I wanted to looses weight so i ask dietician for help. The problem was I was receiving the diet plan in PDF format.\
These PDF was containg recipies about 20 recipies per month so in total about 60 recipies for 3 months. \
This is not a quite number propably working on the recipies adding it to FitAtu app should take me about few hours.\
But since i love automate stuff and im so much exited about RPA system an AI i wanted to build something.

## The Solution:

I want you to present a Web Bot that will fill the recipies from the pdfs i have receive from Respo Application into my FitAtu app.
The bot should be able to:
1. Read the recipies from pdf 
2. Insert them into fitatu app being logged on as me.

This was my problem but the whole system is designed as a configuration driven architecture that allows to extend its scalability into new use cases.
Recurring documents are being processed based on the configuration template that can be either manually created or generated from a batch of existing documents by highliting the buisness need and generating a template for it.\
The system is designed to handle any type of document, image, website scan. Any unstructured text data can be processed.\
The system is designed to easly switch between OCR engines to test the tesseract, donut or llm extraction. Having it as a service easly adapts the system for an external OCR system.\
The LLM system is the local AI service which ensures the privacy and cost especially important for private buisness property.\
The RPA system is a Playwright bot designed to use Chrome and Chrome DevToolsProtocol. It allows to control any web browser and automate tasks on it. Also this system in fact is two services The Playwright Bot controlled by FAST API server and a Browser with pre-loaded user data having access to cookies, sessions.
On the top we have log system that helps to monitor the Bot and its tasks. It also allows to track the progress of the document processing and any errors that may occur during the process. 

The user can see the progres or automations inside a dashboard that allows accesebility for the non-technical users.

## Architecture Overview:

### Data Flow Diagram (DFD) of the system:


