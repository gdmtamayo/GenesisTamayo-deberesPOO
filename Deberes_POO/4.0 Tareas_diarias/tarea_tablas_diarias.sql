-- Crear tabla para el Lunes
CREATE TABLE lunes (
    id SERIAL PRIMARY KEY,
    actividad VARCHAR(255) NOT NULL
);

-- Crear tabla para el Martes
CREATE TABLE martes (
    id SERIAL PRIMARY KEY,
    actividad VARCHAR(255) NOT NULL
);

-- Crear tabla para el Miercoles 
CREATE TABLE miercoles (
    id SERIAL PRIMARY KEY,
    actividad VARCHAR(255) NOT NULL
);

-- Crear tabla para el Jueves (incluye observacion)
CREATE TABLE jueves (
    id SERIAL PRIMARY KEY,
    actividad VARCHAR(255) NOT NULL,
    observacion TEXT
);

-- Datos de prueba para verificar el funcionamiento
INSERT INTO lunes (actividad) VALUES ('Estudiar Flask'), ('Ir al instituto');
INSERT INTO martes (actividad) VALUES ('Realizar un ensayo');
INSERT INTO miercoles (actividad) VALUES ('Hacer la tarea de programación');
INSERT INTO jueves (actividad, observacion) VALUES ('Examen final', 'Estudiar las diapositivas 1 al 5');

