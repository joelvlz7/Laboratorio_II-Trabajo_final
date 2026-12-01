#include <DHT.h>

#define TIPO_DHT DHT11
// Para los LM35
int sensorLM0 = A0;
int sensorLM1 = A1;
int sensorLM2 = A2;
int sensorLM3 = A3;
int sensorLM4 = A4;
int sensorLM5 = A5;
// Para el sensor DHT11 y led
int pin_DHT11 = 8;
int pin_LED = 13;

unsigned long intervaloLecturaMs = 20000;

DHT dht(pin_DHT11, TIPO_DHT);

void setup() {
  Serial.begin(115200);
  dht.begin();
  pinMode(pin_LED, OUTPUT);
}

void loop() {
  static unsigned long ultimaLectura = 0;
  unsigned long ahora = millis();

  if (ahora - ultimaLectura >= intervaloLecturaMs) {
    ultimaLectura = ahora;

    // 1. ENCENDER el LED justo cuando empieza la toma de medida
    digitalWrite(pin_LED, HIGH);

    float temperatura = dht.readTemperature();
    float humedad = dht.readHumidity();

    if (isnan(temperatura) || isnan(humedad)) {
      Serial.println("Error al leer el sensor DHT. Revisa el cable de datos y el tipo de sensor.");
    } else {
      //Serial.print("Temperatura: ");
      Serial.println(temperatura);
      //Serial.print(" C, Humedad: ");
      Serial.println(humedad);
      //Serial.println(" %");
    }
    //Sensor_1
    int valorADC = analogRead(sensorLM0);
    float celsius = ((valorADC / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S1: ");
    Serial.println(celsius);
    //Serial.println(" °C");
    delay(10);
    //Sensor_2
    int valorADC1 = analogRead(sensorLM1);
    float celsius1 = ((valorADC1 / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S2: ");
    Serial.println(celsius1);
    //Serial.println(" °C");
    delay(10);
    //Sensor_3
    int valorADC2 = analogRead(sensorLM2);
    float celsius2 = ((valorADC2 / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S3: ");
    Serial.println(celsius2);
    //Serial.println(" °C");
    delay(10);
    //Sensor_4
    int valorADC3 = analogRead(sensorLM3);
    float celsius3 = ((valorADC3 / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S4: ");
    Serial.println(celsius3);
    //Serial.println(" °C");
    delay(10);
    //Sensor_5
    int valorADC4 = analogRead(sensorLM4);
    float celsius4 = ((valorADC4 / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S5: ");
    Serial.println(celsius4);
    //Serial.println(" °C");
    delay(10);
    //Sensor_6
    int valorADC5 = analogRead(sensorLM5);
    float celsius5 = ((valorADC5 / 1023.0) * 5000.0) /10;
    //Serial.print("Temperatura_S6: ");
    Serial.println(celsius5);
    //Serial.println(" °C");
    delay(10);
    // apaga el LED una vez que terminó todo el proceso de lectura y envío
    delay(200);
    digitalWrite(pin_LED, LOW);
  }

  delay(10);
}
