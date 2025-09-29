"""Client code for Final Project.

Uses threading to communicate with the server. One thread
is for sending messages to the server and one thread is for
getting messages from the server.

Author: Lucius Karki
Class: CSI-275-01
Assignment: Final Project

Certification of Authenticity:
I certify that this is entirely my own work, except where I have given
fully-documented references to the work of others. I understand the definition
and consequences of plagiarism and acknowledge that the assessor of this
assignment may, for the purpose of assessing this assignment:
- Reproduce this assignment and provide a copy to another member of academic
- staff; and/or Communicate a copy of this assignment to a plagiarism checking
- service (which may then retain a copy of this assignment on its database for
- the purpose of future plagiarism checking)
"""

import socket
import threading
import json

HOST = "Localhost"
SERVER_WRITING_PORT = 12000
SERVER_READING_PORT = 12001


def recvall(sock, length):
    """Gets specified amount of bytes"""
    data = b''
    while len(data) < length:
        more = sock.recv(length - len(data))
        if not more:
            raise EOFError('was expecting %d bytes but only received'
                           ' %d bytes before the socket closed'
                           % (length, len(data)))
        data += more
    return data


def set_up_recv_thread(r_sock, username):
    """Gets thread going for getting messages from server"""
    start_msg = ["START", username]
    json_start_msg = json.dumps(start_msg)
    send_length = len(json_start_msg).to_bytes(4, 'big')
    r_sock.sendall(send_length +
                   json_start_msg.encode())  # initiate connection to server
    while True:
        recv_length = r_sock.recv(4)
        length = int.from_bytes(recv_length, 'big')
        try:
            json_msg = recvall(recv_sock, length).decode()
            msg = json.loads(json_msg)
            if not msg:
                exit()
            else:
                print(msg)
        except EOFError:
            print("Length Error")


def set_up_send_thread(s_sock, username):
    """Gets the sending thread going for messages to the server"""
    left = False
    print("Type your message to be sent! There are three actions you can do:")
    print("Broadcast message: send to all the people "
          "on the server (no symbol)")
    print("Private message: send to just one person ('@username'")
    print("Exit the chatroom: type '!exit' to leave")
    print()
    while not left:
        message = input("")
        if "@" == message[0]:  # handles private messages
            recip_usr, just_msg = message.split(" ", 1)
            recip_usr = recip_usr[1:]
            send_string = ["PRIVATE", recip_usr, just_msg, username]
        elif "!" == message[0]:  # handles exit command
            send_string = ["EXIT", username]
            left = True
        else:  # handles broadcast messages
            send_string = ["BROADCAST", message, username]
        json_send_string = json.dumps(send_string)
        send_length = len(json_send_string).to_bytes(4, 'big')
        s_sock.sendall(send_length + json_send_string.encode())
    s_sock.close()


if __name__ == '__main__':
    send_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    recv_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    send_sock.connect((HOST, SERVER_READING_PORT))
    recv_sock.connect((HOST, SERVER_WRITING_PORT))

    username = input("What would you like your username to be? (No spaces): ")
    while " " in username:
        username = input("Please have no spaces in your name: ")

    recv_thread = threading.Thread(target=set_up_recv_thread,
                                   args=(recv_sock, username,)).start()
    send_thread = threading.Thread(target=set_up_send_thread,
                                   args=(send_sock, username,)).start()
