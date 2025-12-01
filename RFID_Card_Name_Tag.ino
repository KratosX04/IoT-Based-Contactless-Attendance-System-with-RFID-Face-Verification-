#include <SPI.h>
#include <MFRC522.h>

constexpr uint8_t RST_PIN = D1;  // GPIO5
constexpr uint8_t SS_PIN  = D2;  // GPIO4

MFRC522 mfrc522(SS_PIN, RST_PIN);
MFRC522::MIFARE_Key key;

int blockNum = 2;                         // Data block
byte blockData[16] = {"Ayush"};           // Name to write
byte readBlockData[18];
byte bufferLen = 18;
MFRC522::StatusCode status;

void setup() {
  Serial.begin(9600);
  SPI.begin();
  mfrc522.PCD_Init();
  Serial.println("Scan a tag to write and read name...");
}

void loop() {
  for (byte i = 0; i < 6; i++) key.keyByte[i] = 0xFF;
  if (!mfrc522.PICC_IsNewCardPresent()) return;
  if (!mfrc522.PICC_ReadCardSerial()) return;

  Serial.println("\n**Card Detected**");

  // --- Convert UID to String ---
  String uidString = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    uidString += String(mfrc522.uid.uidByte[i], HEX);
  }
  uidString.toUpperCase();
  Serial.print("UID String: ");
  Serial.println(uidString);
  // --- Write Name to Tag ---
  WriteDataToBlock(blockNum, blockData);

  // --- Read and Print Name From Tag ---
  ReadDataFromBlock(blockNum, readBlockData);
  Serial.print("Stored Name: ");
  for (int j = 0; j < 16; j++) Serial.write(readBlockData[j]);
  Serial.println();
}
void WriteDataToBlock(int blockNum, byte blockData[]) {
  status = mfrc522.PCD_Authenticate(
    MFRC522::PICC_CMD_MF_AUTH_KEY_A, blockNum, &key, &(mfrc522.uid)
  );
  if (status != MFRC522::STATUS_OK) {
    Serial.print("Write Auth Error: ");
    Serial.println(mfrc522.GetStatusCodeName(status));
    return;
  }
  status = mfrc522.MIFARE_Write(blockNum, blockData, 16);
  Serial.println(status == MFRC522::STATUS_OK
    ? "✔ Data Written Successfully" 
    : "❌ Write Failed");
}
void ReadDataFromBlock(int blockNum, byte readBlockData[]) {
  status = mfrc522.PCD_Authenticate(
    MFRC522::PICC_CMD_MF_AUTH_KEY_A, blockNum, &key, &(mfrc522.uid)
  );
  if (status != MFRC522::STATUS_OK) {
    Serial.print("Read Auth Error: ");
    Serial.println(mfrc522.GetStatusCodeName(status));
    return;
  }
  status = mfrc522.MIFARE_Read(blockNum, readBlockData, &bufferLen);
  Serial.println(status == MFRC522::STATUS_OK
    ? "✔ Read Successful"
    : "❌ Read Failed");
}
