# AWS Text-to-Speech Converter

## Overview
A serverless Text-to-Speech application built using AWS services. Users can submit text, which is converted into speech using Amazon Polly and stored in Amazon S3.

## Services Used
- AWS Lambda
- Amazon Polly
- Amazon S3
- IAM

## Architecture
User → Lambda → Amazon Polly → S3 → Audio File

![Architecture_diagram](https://github.com/IndiraV5/TextToSpeech/blob/main/Architecture_diagram.png)

## Features
- Convert text to speech
- Generate MP3 audio
- Store audio files in S3
- Serverless architecture

## Future Enhancements
- AI-powered text summarization
- PDF upload support
- Multiple voice options
- Frontend dashboard
