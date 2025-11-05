-- ============================================================
-- SCRIPT COMPLETO DO BANCO DE DADOS
-- Sistema: Gestor_PesquisaPG (Carros + Peças)
-- Banco: MySQL 8+
-- Autor: ChatGPT
-- Data: 2025-10-24
-- ============================================================

-- ============================================================
-- 1️⃣ CRIAÇÃO DO BANCO DE DADOS
-- ============================================================
CREATE DATABASE IF NOT EXISTS Gestor_Auto
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE Gestor_Auto;

-- ============================================================
-- 2️⃣ TABELAS BÁSICAS
-- ============================================================

-- ==============================
-- Tabela: Usuario
-- ==============================
CREATE TABLE Usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    tipo_usuario VARCHAR(50) NOT NULL,
    ativo TINYINT(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Loja
-- ==============================
CREATE TABLE Loja (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    endereco VARCHAR(255) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(100),
    cnpj VARCHAR(20),
    fundacao YEAR,
    descricao TEXT,
    banner TEXT,
    img_fachada TEXT,
    logo TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Redes_Sociais
-- ==============================
CREATE TABLE Redes_Sociais (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    url VARCHAR(255) NOT NULL,
    icone VARCHAR(100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Relacionamento Loja x Redes_Sociais (N:N)
-- ==============================
CREATE TABLE Loja_Redes_Sociais (
    loja_id INT NOT NULL,
    redes_sociais_id INT NOT NULL,
    PRIMARY KEY (loja_id, redes_sociais_id),
    CONSTRAINT fk_loja_rs_loja FOREIGN KEY (loja_id) REFERENCES Loja(id) ON DELETE CASCADE,
    CONSTRAINT fk_loja_rs_rede FOREIGN KEY (redes_sociais_id) REFERENCES Redes_Sociais(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Telefones_Cadastrados
-- ==============================
CREATE TABLE Telefones_Cadastrados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    telefone VARCHAR(20) NOT NULL,
    whatsapp TINYINT(1) DEFAULT 0,
    principal TINYINT(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Relacionamento Loja x Telefones_Cadastrados (N:N)
-- ==============================
CREATE TABLE Loja_Telefones (
    loja_id INT NOT NULL,
    telefone_id INT NOT NULL,
    PRIMARY KEY (loja_id, telefone_id),
    CONSTRAINT fk_loja_tel_loja FOREIGN KEY (loja_id) REFERENCES Loja(id) ON DELETE CASCADE,
    CONSTRAINT fk_loja_tel_tel FOREIGN KEY (telefone_id) REFERENCES Telefones_Cadastrados(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Relacionamento Loja x Usuario (N:N)
-- ==============================
CREATE TABLE Loja_Usuario (
    loja_id INT NOT NULL,
    usuario_id INT NOT NULL,
    PRIMARY KEY (loja_id, usuario_id),
    CONSTRAINT fk_loja_user_loja FOREIGN KEY (loja_id) REFERENCES Loja(id) ON DELETE CASCADE,
    CONSTRAINT fk_loja_user_user FOREIGN KEY (usuario_id) REFERENCES Usuario(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 3️⃣ TABELAS DE VEÍCULOS
-- ============================================================

-- ==============================
-- Tabela: Carro
-- ==============================
CREATE TABLE Carro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    descricao TEXT,
    preco DECIMAL(10,2),
    preco_novo DECIMAL(10,2),
    img_src TEXT,
    info_adicionais TEXT,
    ano INT,
    km INT,
    usado TINYINT(1) DEFAULT 0,
    automatico TINYINT(1) DEFAULT 0,
    vendido TINYINT(1) DEFAULT 0,
    valor_venda DECIMAL(10,2),
    valor_compra DECIMAL(10,2),
    data_venda DATE,
    ativo TINYINT(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Galeria_Carro
-- ==============================
CREATE TABLE Galeria_Carro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carro_id INT NOT NULL,
    imagem TEXT,
    CONSTRAINT fk_galeria_carro FOREIGN KEY (carro_id) REFERENCES Carro(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Atributos_Carro
-- ==============================
CREATE TABLE Atributos_Carro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carro_id INT NOT NULL,
    titulo VARCHAR(255),
    especificacao VARCHAR(255),
    icone VARCHAR(255),
    CONSTRAINT fk_atributos_carro FOREIGN KEY (carro_id) REFERENCES Carro(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 4️⃣ CLIENTES
-- ============================================================
CREATE TABLE Cliente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(100) NOT NULL,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    carro_interesse INT,
    observacao TEXT,
    notificado TINYINT(1) DEFAULT 0,
    requisicao_site TINYINT(1) DEFAULT 0,
    respondido TINYINT(1) DEFAULT 0,
    CONSTRAINT fk_cliente_carro FOREIGN KEY (carro_interesse) REFERENCES Carro(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 5️⃣ MÓDULO DE PRODUTOS (PEÇAS)
-- ============================================================

-- ==============================
-- Tabela: Categoria_Produto
-- ==============================
CREATE TABLE Categoria_Produto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Produto (Peças / Acessórios)
-- ==============================
CREATE TABLE Produto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    descricao TEXT,
    preco DECIMAL(10,2) NOT NULL,
    quantidade_estoque INT DEFAULT 0,
    codigo_barra VARCHAR(50),
    marca VARCHAR(100),
    modelo_carro VARCHAR(100),
    categoria_id INT,
    imagem TEXT,
    ativo TINYINT(1) DEFAULT 1,
    CONSTRAINT fk_produto_categoria FOREIGN KEY (categoria_id)
        REFERENCES Categoria_Produto(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 6️⃣ VENDAS
-- ============================================================

-- ==============================
-- Tabela: Venda
-- ==============================
CREATE TABLE Venda (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT,
    usuario_id INT,
    data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    valor_total DECIMAL(10,2),
    tipo_venda ENUM('carro', 'peca') NOT NULL,
    observacao TEXT,
    CONSTRAINT fk_venda_cliente FOREIGN KEY (cliente_id) REFERENCES Cliente(id),
    CONSTRAINT fk_venda_usuario FOREIGN KEY (usuario_id) REFERENCES Usuario(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Venda_Produto
-- ==============================
CREATE TABLE Venda_Produto (
    venda_id INT NOT NULL,
    produto_id INT NOT NULL,
    quantidade INT DEFAULT 1,
    preco_unitario DECIMAL(10,2),
    PRIMARY KEY (venda_id, produto_id),
    CONSTRAINT fk_vp_venda FOREIGN KEY (venda_id) REFERENCES Venda(id) ON DELETE CASCADE,
    CONSTRAINT fk_vp_produto FOREIGN KEY (produto_id) REFERENCES Produto(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==============================
-- Tabela: Venda_Carro
-- ==============================
CREATE TABLE Venda_Carro (
    venda_id INT NOT NULL,
    carro_id INT NOT NULL,
    valor_vendido DECIMAL(10,2),
    PRIMARY KEY (venda_id, carro_id),
    CONSTRAINT fk_vc_venda FOREIGN KEY (venda_id) REFERENCES Venda(id) ON DELETE CASCADE,
    CONSTRAINT fk_vc_carro FOREIGN KEY (carro_id) REFERENCES Carro(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- ✅ FIM DO SCRIPT
-- ============================================================
