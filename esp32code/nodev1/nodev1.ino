#include <WiFi.h> //adds the library to include wifi functionality and DHT Temp sensor
#include <DHT.h>


const char* ssid = "Your-local-friendly-LAN"; // The SSID is the name of the wifi LAN, in my case a hotspot from my phone.
const char* password = "iamahouse2627"; //the password for the respective wifi LAN

const int outputA = 12; //assign the number of the GPIO on the ESP32 for the output relays
const int outputB = 13;


const int lightsensor = 35; //The pin numbers of the sensors on the ESP32 GPIOs
#define DHTPIN 34 //defines DHTPIN as pin 34
#define DHTTYPE DHT11 //Defines DHTTYPE as a dht11 sensor rather than DHT22

DHT dht(DHTPIN, DHTTYPE);

int lightval = 0; //variables to store state of the sensors
int tempval = 0;

void setup() { //this code runs once when it is powered on
    Serial.begin(115200); //this starts the connection with a serial console
    Serial.println("Hello World!");
    Serial.println(ssid);
    WiFi.begin(ssid,password); //this starts the wifi connection, attempting to connect to the network
    while (WiFi.status() != WL_CONNECTED) { //loop runs while it is not connected
        delay(500); //waits 0.5 seconds
        Serial.print("#"); //shows that it is still trying to connect
    }

    Serial.println("");
    Serial.println("Connected Successfuly");
    Serial.println(WiFi.localIP());

    dht.begin(); //starts dht sensor readings.
}

void loop() { //runs indefinitely
    delay(1000); //waits 1 second
    float tempval = dht.readTemperature(); //reads temperature values
    Serial.println(tempval);
}