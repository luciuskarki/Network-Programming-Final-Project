"""Server code for Final Project.

Uses threading to communicate with the clients that connect.
Has a new thread for each client that joins the chatroom.
Has two main threads, one spins the new threads for clients and
the other gets connections to put into the global variable.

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
import json
import socket
import threading

HOST = "Localhost"
SERVER_WRITING_PORT = 12000
SERVER_READING_PORT = 12001

chatters = []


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


def set_up_client_thread(sock):
    """Initiates the thread for client which handles messages."""
    msg = ""
    while msg != "EXIT":
        recv_length = sock.recv(4)
        length = int.from_bytes(recv_length, 'big')
        json_message_info = recvall(sock, length).decode()
        message_info = json.loads(json_message_info)
        if message_info[0] == "EXIT":  # handles exit command
            msg = message_info[0]
            send_msg = message_info[1] + " has left the chat."
            json_send_msg = json.dumps(send_msg)
            send_length = len(json_send_msg).to_bytes(4, 'big')
            for chatter in chatters:
                chatter[0].sendall(send_length + json_send_msg.encode())
            print(send_msg)
            for chatter in chatters:
                if chatter[1] == message_info[1]:
                    chatters.remove(chatter)
        elif message_info[0] == "BROADCAST":  # handles broadcast message
            msg = message_info[1]
            for chatter in chatters:
                send_msg = message_info[2] + ": " + msg
                json_send_msg = json.dumps(send_msg)
                send_length = len(json_send_msg).to_bytes(4, 'big')
                chatter[0].sendall(send_length + json_send_msg.encode())
            print(send_msg)
        elif message_info[0] == "PRIVATE":  # handles private message
            msg = message_info[2]
            send_msg = "<Private> " + message_info[3] + ": " + msg
            json_send_msg = json.dumps(send_msg)
            send_length = len(json_send_msg).to_bytes(4, 'big')
            for chatter in chatters:
                if chatter[1] == message_info[1]:
                    chatter[0].sendall(send_length + json_send_msg.encode())
                    print(send_msg)


def set_up_reading_thread(listener):
    """Gets new reading threads going for clients that connect"""
    listener.listen()
    while True:
        sock, addr = listener.accept()
        client_thread = threading.Thread(target=set_up_client_thread,
                                         args=(sock,)).start()


def set_up_writing_thread(listener):
    """Gets the thread for sending the messages to clients ready"""
    listener.listen()
    while True:
        sock, addr = listener.accept()
        recv_length = sock.recv(4)
        length = int.from_bytes(recv_length, 'big')
        json_start_info = recvall(sock, length).decode()
        msg, username = json.loads(json_start_info)
        if msg != "START":
            sock.close()
        chatters.append([sock, username])


if __name__ == '__main__':
    writing_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    reading_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    writing_sock.bind((HOST, SERVER_WRITING_PORT))
    reading_sock.bind((HOST, SERVER_READING_PORT))

    writing_thread = threading.Thread(target=set_up_writing_thread,
                                      args=(writing_sock,)).start()
    reading_thread = threading.Thread(target=set_up_reading_thread,
                                      args=(reading_sock,)).start()
