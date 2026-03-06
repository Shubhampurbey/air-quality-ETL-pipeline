CREATE TABLE air_quality (

id SERIAL PRIMARY KEY,

country VARCHAR(50),
state VARCHAR(100),
city VARCHAR(100),
station VARCHAR(200),

last_update TIMESTAMP,

latitude FLOAT,
longitude FLOAT,

pollutant_id VARCHAR(50),

pollutant_min FLOAT,
pollutant_max FLOAT,
pollutant_avg FLOAT
);