// RFID + Google Sheet Attendance (No LCD / No Buzzer)
#include <SPI.h>
#include <MFRC522.h>
#include <Arduino.h>
#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClientSecureBearSSL.h>

// ----- PIN CONNECTIONS -----
#define RST_PIN  D1     // RFID RST
#define SS_PIN   D2     // RFID SDA

// SPI PINS (Do NOT change):
// SCK  → D5
// MOSI → D7
// MISO → D6

MFRC522 mfrc522(SS_PIN, RST_PIN);
MFRC522::MIFARE_Key key;
MFRC522::StatusCode status;

int blockNum = 2;
byte bufferLen = 18;
byte readBlockData[18];

String card_holder_name;
const String sheet_url = "https://script.google.com/macros/s/AKfycbwodZuICSb-WVbYNnltMOCBB3IK0GBZRRG9a0KH69bxmICho5s-jZTE7VjI0GSgBmJrNQ/exec?name=";  // <-- CHANGE THIS!!

// WiFi credentials
#define WIFI_SSID     "A"         // <-- CHANGE THIS!!
#define WIFI_PASSWORD "1234567890"     // <-- CHANGE THIS!!

void setup() {
  Serial.begin(115200);

  // Wi-Fi Connection
  Serial.println("\nConnecting to WiFi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(300);
    Serial.print(".");
  }
  Serial.println("\nWiFi Connected!");
  Serial.print("IP: ");
  Serial.println(WiFi.localIP());

  // RFID init
  SPI.begin();
  mfrc522.PCD_Init();
  Serial.println("Scan your RFID card...");
}

void loop() {
  if (!mfrc522.PICC_IsNewCardPresent()) return;
  if (!mfrc522.PICC_ReadCardSerial()) return;

  Serial.println("\nCard Detected!");
  ReadDataFromBlock(blockNum, readBlockData);

  String name = String((char*)readBlockData);
  name.trim();
  Serial.print("Stored Name: ");
  Serial.println(name);

  sendToGoogleSheet(name);
  delay(3000);
}

void sendToGoogleSheet(String name) {
  if (WiFi.status() == WL_CONNECTED) {
    std::unique_ptr<BearSSL::WiFiClientSecure> client(new BearSSL::WiFiClientSecure);
    client->setInsecure();

    HTTPClient https;
    String url = sheet_url + name;

    Serial.println("Sending to Google Sheet: " + url);

    if (https.begin(*client, url)) {
      int httpCode = https.GET();
      if (httpCode > 0) {
        Serial.printf("Data Sent! Response Code: %d\n", httpCode);
      } else {
        Serial.printf("Error: %s\n", https.errorToString(httpCode).c_str());
      }
      https.end();
    } else {
      Serial.println("Connection to Google Sheet Failed!");
    }
  }
}

void ReadDataFromBlock(int blockNum, byte readBlockData[]) {
  for (byte i = 0; i < 6; i++) key.keyByte[i] = 0xFF;

  status = mfrc522.PCD_Authenticate(
    MFRC522::PICC_CMD_MF_AUTH_KEY_A, blockNum, &key, &(mfrc522.uid)
  );

  if (status != MFRC522::STATUS_OK) return;
  status = mfrc522.MIFARE_Read(blockNum, readBlockData, &bufferLen);

  if (status != MFRC522::STATUS_OK) {
    Serial.println("Read Failed!");
  }
}

