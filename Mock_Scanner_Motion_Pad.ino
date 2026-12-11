int FSR[12];


void setup() {
  //Serial.begin(115200);
  Serial.begin(9600);
}

void loop() {
  // put your main code here, to run repeatedly:
 for (int i = 0; i < 12; i++) 
 {
 FSR[i] = 1023-analogRead(i);

 // FSR[i] = analogRead(i);

/*if(FSR[i] < 5){
    FSR[i] = 0;
}
else{
    FSR[i] = log(FSR[i])/log(1.015);
}*/

 Serial.print(FSR[i]);
  if (i < 12) 
    Serial.print(" , ");
 }
Serial.println();
delay(50);
}
