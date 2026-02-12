#include <WiFi.h>
#include <HTTPClient.h>

const int ldrPin = 34;
const int ledPin = 2; // Onboard LED for simulation

String ssid = ""; String pass = "";

void getWifi() {
  Serial.println("\n--- Smart City Setup ---");
  Serial.println("Enter SSID:"); while (Serial.available() == 0) {}
  ssid = Serial.readStringUntil('\n'); ssid.trim();
  Serial.println("Enter Pass:"); while (Serial.available() == 0) {}
  pass = Serial.readStringUntil('\n'); pass.trim();
}

void setup() {
  Serial.begin(115200);
  pinMode(ledPin, OUTPUT);
  getWifi();
  WiFi.begin(ssid.c_str(), pass.c_str());
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
}

void loop() {
  int luxRaw = analogRead(ldrPin);
  int brightness = map(luxRaw, 0, 4095, 255, 0); // Dim as light increases
  analogWrite(ledPin, brightness);

  HTTPClient http;
  http.begin("http://your-city-app.com/update");
  http.addHeader("Content-Type", "application/json");
  String payload = "{\"lux\":" + String(luxRaw) + ",\"pwr\":" + String(brightness) + "}";
  http.POST(payload);
  http.end();
  delay(3000);
}
