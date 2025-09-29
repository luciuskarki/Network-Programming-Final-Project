This project is made in python and makes use of the socket library. It uses ports 12000 and 12001. It consists of two files, a server and a client. The server hosts all the clients and displays every message sent between clients to the console, kind of like a chat log. The client side allows users to enter as many messages as they would like while also showing messages from other people as well.

How to use:

Navigate to your IDE that you like to use and open up both of the files given in this folder. Run the server file first, then run the client side. 

If you would like to have multiple client connections, then make a copy of the client file and then run that too.

Once running you have four options as the client. As the client you can do three things: A broadcast message, A private message, and exit. 

A broadcast message goes to everybody in the chatroom. To do this there is no need for special characters. All you have to do is type in the message and hit enter.

A private message goes to one person in the server of your choosing. Make sure you know their username before you do this (you have to type it in correctly). It uses the '@' symbol. All you have to do is @<username> and then your message afterwards. 
It will look like this: 

'@frank hello!'

If there is a user named frank in the chatroom, they will get the message from you and they will know it is from you. If you get a message the way you tell if it is private is if it is prefixed with:

<private>

That is the identifier for the private message.

Finally there is the exit. You do this when you want to leave the chatrooom. It uses the '!' character and when you want to leave you have to do something like this:

'!exit'

That will send a message to everybody else saying you have left the server and then you will be disconnected.
