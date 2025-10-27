
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS maintenance;
DROP TABLE IF EXISTS appointment;




CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_name TEXT UNIQUE
);



CREATE TABLE employees (
  Worker_id TEXT PRIMARY KEY,
  First_name TEXT NOT NULL,
  Last_name TEXT NOT NULL
);


CREATE TABLE maintenance (
  Hair_services TEXT NOT NULL,
  Hair_colors TEXT NOT NULL,
  Hair_prices TEXT NOT NULL
);

CREATE TABLE appointment(
appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
username_id TEXT NOT NULL,
month_and_text_id TEXT NOT NULL,
time_slot TEXT NOT NULL,
services_for_hair TEXT NOT NULL,
stylist_id TEXT NOT NULL
);



INSERT INTO employees VALUES ('M1','Miranda','S');
INSERT INTO employees VALUES ('J2','Jason','V');
INSERT INTO employees VALUES ('K3','Kira','L');
INSERT INTO employees VALUES ('Z4','Zeke','S');


INSERT INTO maintenance VALUES ('Haircut','N/A','$60');
INSERT INTO maintenance VALUES ('Styling','N/A','$85');
INSERT INTO maintenance VALUES ('Coloring','N/A','$100');




SELECT * FROM appointment;