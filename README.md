## Problem Statement:
Design and develop an online chat system, named ClassChat, to be used for communications and discussions among students in a class. The ClassChat is to offer a software platform including the function of enabling students to chat with Instructor and other students for any necessary discussions, i.e., homework problems.

## ClassChat 
'ClassChat' is a online chat application designed for students to communicate and discuss with the instructor and their classmates for any necessary discussion, e.g., homework problem

## Table of Contents
- [Features](#features)
- [Functionality](#functionality)
- [Technologies](#technologies)
- [Run](#run)

## Features

1. **Client-Server TCP Text Communication**: Text-based communication between clients using TCP/IP connections. 
2. **Client with I/O Multiplexing**: Clients can both send and receive messages at the same time. This is done through the select() Python method.
3. **Multi-Thread Server**: Multiple students can communicate at the same time using threads and server thread management. This is done through the Python socketserver module.
4. **Selective Client-Client Communication**: Clients can choose what exact other clients they want to send a message to, instead of sending to the entire class. This is done by using specified formatting in a text message.

## Functionality

The 'ClassChat' system runs on a client-server architecture where all users communicate through the server. Several clients can communicate at the same time.

- **Server**: Handles client communications, message routing, and manages clients. Uses multi-threading and Python's socketserver module to manage multiple users
- **Client**: Connects to the server and handles sending and receiving chat messages

## Technologies

- **Socket Programming**: Uses TCP connections for client-client communications
- **Threading**: Each client manages a thread to send and receive messages

## Run

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/ClassChat.git
   cd ClassChat

2. **Run the server**
   ```bash
   $python ClassChatServer.py

3. **Run the client**
   ```bash
   $python ClassChatClient.py
A prompt will ask for 'name' when user wants to join the chatroom.

## About
This is designed and written by `Brannon.`
