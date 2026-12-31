const int PWM_PIN = 9;
const int PIN_VIN = A0;
const int PIN_VDIODE = A1;

void setup() {
  Serial.begin(115200);
  pinMode(PWM_PIN, OUTPUT);
  analogWrite(PWM_PIN, 0);
}

void loop() {
  // Wait for Python to send 'S' to start a sweep
  if (Serial.available() > 0) {
    char cmd = Serial.read();
    if (cmd == 'S') {
      for (int pwm = 0; pwm <= 255; pwm += 2) {
        analogWrite(PWM_PIN, pwm);
        delay(250); // Wait 250ms (> 1 time constant) for RC filter to settle

        // Average 16 ADC samples to reduce noise
        long sumIn = 0;
        long sumDiode = 0;
        for (int i = 0; i < 16; i++) {
          sumIn += analogRead(PIN_VIN);
          sumDiode += analogRead(PIN_VDIODE);
          delay(2);
        }

        float vIn = (sumIn / 16.0) * (5.0 / 1023.0);
        float vDiode = (sumDiode / 16.0) * (5.0 / 1023.0);

        Serial.print(vIn, 4);
        Serial.print(",");
        Serial.println(vDiode, 4);
      }

      analogWrite(PWM_PIN, 0); // Turn off output when done
      Serial.println("DONE");
    }
  }
}