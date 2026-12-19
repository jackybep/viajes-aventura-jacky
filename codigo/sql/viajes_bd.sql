-- =====================================================================
-- Viajes Aventura - Script de creación de la base de datos (MySQL)
-- Se ejecuta UNA vez en phpMyAdmin (pestaña SQL).
-- Es seguro ejecutarlo varias veces: usa IF NOT EXISTS y no borra datos.
-- =====================================================================

CREATE DATABASE IF NOT EXISTS viajes_bd
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE viajes_bd;

-- ---------------------------------------------------------------------
-- Tabla usuario (clase Usuario)
-- hash_contrasena guarda el hash de bcrypt (60 bytes), nunca la clave.
-- rol solo admite 'administrador' o 'cliente' (ENUM).
-- El programa solo registra clientes. Para tener un administrador,
-- primero se registra como cliente y luego se cambia su rol en phpMyAdmin:
--   UPDATE usuario SET rol = 'administrador' WHERE correo = 'correo@ejemplo.cl';
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS usuario (
    id_usuario       INT AUTO_INCREMENT PRIMARY KEY,
    nombre           VARCHAR(50)  NOT NULL,
    apellido         VARCHAR(50)  NOT NULL,
    correo           VARCHAR(100) NOT NULL UNIQUE,
    hash_contrasena  VARBINARY(60) NOT NULL,
    rol              ENUM('administrador', 'cliente') NOT NULL DEFAULT 'cliente'
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Tabla destino (clase Destino)
-- costo en DECIMAL(10,2): MySQL lo guarda exacto y Python lo usa como float.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS destino (
    id_destino   INT AUTO_INCREMENT PRIMARY KEY,
    nombre       VARCHAR(80)  NOT NULL UNIQUE,
    descripcion  VARCHAR(255) NOT NULL,
    costo        DECIMAL(10, 2) NOT NULL,
    CONSTRAINT chk_destino_costo CHECK (costo > 0)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Tabla paquete_turistico (clase PaqueteTuristico)
-- La lista de destinos NO es una columna: va en paquete_destino.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS paquete_turistico (
    id_paquete    INT AUTO_INCREMENT PRIMARY KEY,
    nombre        VARCHAR(80) NOT NULL UNIQUE,
    fecha_inicio  DATE NOT NULL,
    fecha_fin     DATE NOT NULL,
    cupos         INT  NOT NULL,
    CONSTRAINT chk_paquete_fechas CHECK (fecha_fin >= fecha_inicio),
    CONSTRAINT chk_paquete_cupos  CHECK (cupos >= 0)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Tabla intermedia paquete_destino (clase PaqueteDestino)
-- Clave primaria compuesta: un destino no se repite dentro de un paquete.
-- Si se borra un paquete, se borran sus vínculos (CASCADE).
-- Un destino usado en algún paquete NO se puede borrar (RESTRICT).
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS paquete_destino (
    id_paquete  INT NOT NULL,
    id_destino  INT NOT NULL,
    PRIMARY KEY (id_paquete, id_destino),
    CONSTRAINT fk_pd_paquete FOREIGN KEY (id_paquete)
        REFERENCES paquete_turistico (id_paquete)
        ON DELETE CASCADE,
    CONSTRAINT fk_pd_destino FOREIGN KEY (id_destino)
        REFERENCES destino (id_destino)
        ON DELETE RESTRICT
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Tabla reserva (clase Reserva)
-- estado solo admite los 3 valores del diagrama.
-- RESTRICT: no se puede borrar un usuario o paquete con reservas
-- (así el historial de reservas nunca queda huérfano).
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS reserva (
    id_reserva         INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario         INT NOT NULL,
    id_paquete         INT NOT NULL,
    fecha_reserva      DATE NOT NULL,
    cantidad_personas  INT  NOT NULL,
    total              DECIMAL(10, 2) NOT NULL,
    estado             ENUM('confirmada', 'cancelacion_solicitada', 'cancelada')
                       NOT NULL DEFAULT 'confirmada',
    CONSTRAINT chk_reserva_personas CHECK (cantidad_personas > 0),
    CONSTRAINT chk_reserva_total    CHECK (total >= 0),
    CONSTRAINT fk_reserva_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario)
        ON DELETE RESTRICT,
    CONSTRAINT fk_reserva_paquete FOREIGN KEY (id_paquete)
        REFERENCES paquete_turistico (id_paquete)
        ON DELETE RESTRICT
) ENGINE = InnoDB;
