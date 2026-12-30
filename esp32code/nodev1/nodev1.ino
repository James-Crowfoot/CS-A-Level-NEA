#include <WiFi.h> //adds the library to include wifi functionality and DHT Temp sensor
#include <DHT.h>

#include <HTTPClient.h> //Adds HTTP POST and GET request abilites

#include <ESPAsyncWebServer.h> //web server library so I can recieve requests from the server sent to the node

AsyncWebServer server(80); // sets up web server on port 80

String serverName = "http://10.217.45.93:5000/node/128/"; //Server IP/node/node unique fingerprint


const char* ssid = "Your-local-friendly-LAN"; // The SSID is the name of the wifi LAN, in my case a hotspot from my phone.
const char* password = "iamahouse2627"; //the password for the respective wifi LAN

const int outputApin = 2; //assign the number of the GPIO on the ESP32 for the output relays, 2 is the built in LED
const int outputBpin = 13;

#define outputA outputApin //defines outputApin as outputA

const int lightsensor = 35; //The pin numbers of the sensors on the ESP32 GPIOs
#define DHTPIN 4 //defines DHTPIN as pin 34
#define DHTTYPE DHT11 //Defines DHTTYPE as a dht11 sensor rather than DHT22

DHT dht(DHTPIN, DHTTYPE); //sets up DHT Sensor

int lightval = 0; //variables to store state of the sensors
int tempval = 0;


void setup() { //this code runs once when it is powered on
    Serial.begin(115200); //this starts the connection with a serial console
    Serial.println("GOOOOOOOOOOOOOOD MORNING VIETNAAAAAAAAAAAM!"); //sends a message to show the connection has started. this is silly because it brings me joy.
    Serial.println(ssid);
    WiFi.begin(ssid,password); //this starts the wifi connection, attempting to connect to the network

    while (WiFi.status() != WL_CONNECTED) { //loop runs while it is not connected
        delay(500); //waits 0.5 seconds
        Serial.print("#"); //shows that it is still trying to connect
    }

    Serial.println("");
    Serial.println("Connected Successfuly");
    Serial.println(WiFi.localIP()); //prints out the node's ip

    dht.begin(); //starts dht sensor readings.

    pinMode(outputA,OUTPUT); //sets up output A as an output pin as opposed to input.

    server.on("/on1", HTTP_GET, [](AsyncWebServerRequest *request){ //what happens when the server recieves a request on /on1
    Serial.println("output A on"); //outputs to serial monitor that a request has been received
    digitalWrite(outputA,HIGH); //sets the output to high
    request->send(200, "text/plain", "OK"); //returns the Status code 200, and OK to tell the server that it has occurred successfully. 
    });
    
    server.on("/off1", HTTP_GET, [](AsyncWebServerRequest *request){ //what happens when the server recieves a request on /off1
    Serial.println("output A off"); //outputs to serial monitor that a request has been received
    digitalWrite(outputA,LOW); //sets the output to low
    request->send(200, "text/plain", "OK"); //returns the Status code 200, and OK to tell the server that it has occurred successfully. 
    });
    

    // Start server
    server.begin(); 

}

void loop() { //runs indefinitely
    delay(2000); //waits 1 second
    float tempval = dht.readTemperature(); //reads temperature values
    Serial.println(tempval); //prints the temperature value
    
    String serverPath = serverName + tempval; //forms full url to send request to
    
    HTTPClient http; //creates object
    http.begin(serverPath.c_str());
      
    // Send HTTP GET request to recieve response from server
    int httpResponseCode = http.GET();
      
    // returns the response code after sending the GET request.
    if (httpResponseCode>0) {
        Serial.print("HTTP Response code: ");
        Serial.println(httpResponseCode);
    }
    else if (httpResponseCode == 400) {
        Serial.println("HTTP Response Code 400: checksum failed :( uh oh");
    }
    else {
        //if it fails to reach the server, it tries other server IPs, depending on which hotspot it is connected to that I am using to test.
        Serial.print("Error code: ");
        Serial.println(httpResponseCode);
        if (serverName == "http://10.217.45.93:5000/node/128/"){
            serverName = "http://192.168.1.78:5000/node/128/"; //switch to laptop hotspot ip
        }
        else if (serverName = "http://192.168.1.78:5000/node/128"){
            serverName = "http://192.168.137.229:5000/node/128/"; //set back to mobile hotspot ip
        }
        else if (serverName = "http://192.168.137.229:5000/node/128"){
            serverName = "http://10.217.45.93:5000/node/128/"; //set back to mobile hotspot ip
        }
    }
    http.end();

}