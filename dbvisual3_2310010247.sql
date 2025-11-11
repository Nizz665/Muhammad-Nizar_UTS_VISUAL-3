-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Nov 11, 2025 at 03:37 PM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dbvisual3_2310010247`
--

-- --------------------------------------------------------

--
-- Table structure for table `alat_tangkap`
--

CREATE TABLE `alat_tangkap` (
  `id_alattangkap` varchar(4) NOT NULL,
  `nama_alattangkap` varchar(255) NOT NULL,
  `jumlah` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `alat_tangkap`
--

INSERT INTO `alat_tangkap` (`id_alattangkap`, `nama_alattangkap`, `jumlah`) VALUES
('A001', 'Jaring Ingsang', 20),
('A002', 'Pancing', 35);

-- --------------------------------------------------------

--
-- Table structure for table `ikan`
--

CREATE TABLE `ikan` (
  `id_ikan` varchar(4) NOT NULL,
  `id_jenisikan` varchar(4) NOT NULL,
  `nama_ikan` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `ikan`
--

INSERT INTO `ikan` (`id_ikan`, `id_jenisikan`, `nama_ikan`) VALUES
('I001', 'J001', 'Ikan Mas'),
('I002', 'J003', 'Ikan Lele');

-- --------------------------------------------------------

--
-- Table structure for table `jenis_ikan`
--

CREATE TABLE `jenis_ikan` (
  `id_jenisikan` varchar(4) NOT NULL,
  `nama_jenisikan` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `jenis_ikan`
--

INSERT INTO `jenis_ikan` (`id_jenisikan`, `nama_jenisikan`) VALUES
('J001', 'Ikan Air Tawar'),
('J002', 'Ikan Air Laut'),
('J003', 'Ikan Air Asim');

-- --------------------------------------------------------

--
-- Table structure for table `kawasan_budidaya`
--

CREATE TABLE `kawasan_budidaya` (
  `id_kawasanbudidaya` varchar(5) NOT NULL,
  `nama_kawasanbudidaya` varchar(255) NOT NULL,
  `luas_kawasanbudidaya` varchar(20) NOT NULL,
  `jenis_budidaya` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `kawasan_budidaya`
--

INSERT INTO `kawasan_budidaya` (`id_kawasanbudidaya`, `nama_kawasanbudidaya`, `luas_kawasanbudidaya`, `jenis_budidaya`) VALUES
('KB001', 'Tambak Basirih', '20Ha', 'Udang'),
('KB002', 'Tambak Alalak', '15Ha', 'Bandeng');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `ikan`
--
ALTER TABLE `ikan`
  ADD PRIMARY KEY (`id_ikan`),
  ADD KEY `fk_jenisikan` (`id_jenisikan`);

--
-- Indexes for table `jenis_ikan`
--
ALTER TABLE `jenis_ikan`
  ADD PRIMARY KEY (`id_jenisikan`);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `ikan`
--
ALTER TABLE `ikan`
  ADD CONSTRAINT `fk_jenisikan` FOREIGN KEY (`id_jenisikan`) REFERENCES `jenis_ikan` (`id_jenisikan`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
