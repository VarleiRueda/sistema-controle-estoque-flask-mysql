-- ============================================================
-- PIT-II - Sistema de Controle de Estoque
-- Projeto físico do banco de dados (MySQL 8+)
-- ============================================================

CREATE DATABASE IF NOT EXISTS estoque_pit2
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE estoque_pit2;

DROP TABLE IF EXISTS movimentacoes;
DROP TABLE IF EXISTS produtos;
DROP TABLE IF EXISTS categorias;

-- ------------------------------------------------------------
-- Classe Categoria -> tabela categorias
-- ------------------------------------------------------------
CREATE TABLE categorias (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  nome       VARCHAR(80)  NOT NULL,
  descricao  VARCHAR(255) NULL,
  criado_em  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_categorias_nome (nome)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Classe Produto -> tabela produtos
-- (Categoria 1 --- N Produto)
-- ------------------------------------------------------------
CREATE TABLE produtos (
  id             INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  codigo         VARCHAR(30)   NOT NULL,
  nome           VARCHAR(120)  NOT NULL,
  categoria_id   INT UNSIGNED  NOT NULL,
  preco          DECIMAL(10,2) NOT NULL,
  quantidade     INT           NOT NULL DEFAULT 0,
  estoque_minimo INT           NOT NULL DEFAULT 5,
  criado_em      TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_produtos_codigo (codigo),
  KEY idx_produtos_categoria (categoria_id),
  CONSTRAINT fk_produtos_categoria
    FOREIGN KEY (categoria_id) REFERENCES categorias (id)
    ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT ck_produtos_preco CHECK (preco >= 0),
  CONSTRAINT ck_produtos_qtd   CHECK (quantidade >= 0)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Classe Movimentacao -> tabela movimentacoes
-- (Produto 1 --- N Movimentacao)
-- ------------------------------------------------------------
CREATE TABLE movimentacoes (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  produto_id  INT UNSIGNED NOT NULL,
  tipo        ENUM('ENTRADA','SAIDA') NOT NULL,
  quantidade  INT          NOT NULL,
  observacao  VARCHAR(255) NULL,
  criado_em   TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_mov_produto (produto_id),
  CONSTRAINT fk_mov_produto
    FOREIGN KEY (produto_id) REFERENCES produtos (id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT ck_mov_qtd CHECK (quantidade > 0)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Dados de exemplo
-- ------------------------------------------------------------
INSERT INTO categorias (nome, descricao) VALUES
  ('Periféricos',  'Mouses, teclados e headsets'),
  ('Armazenamento','SSDs, HDs e pen drives'),
  ('Redes',        'Roteadores, cabos e switches');

INSERT INTO produtos (codigo, nome, categoria_id, preco, quantidade, estoque_minimo) VALUES
  ('PER-001', 'Mouse óptico USB',      1,  39.90, 25, 5),
  ('PER-002', 'Teclado ABNT2',         1,  89.90,  3, 5),
  ('ARM-001', 'SSD 480GB SATA',        2, 249.00, 12, 4),
  ('RED-001', 'Cabo de rede Cat6 2m',  3,  14.50, 60, 10);

INSERT INTO movimentacoes (produto_id, tipo, quantidade, observacao) VALUES
  (1, 'ENTRADA', 25, 'Estoque inicial'),
  (2, 'ENTRADA',  8, 'Estoque inicial'),
  (2, 'SAIDA',    5, 'Venda balcão'),
  (3, 'ENTRADA', 12, 'Estoque inicial'),
  (4, 'ENTRADA', 60, 'Estoque inicial');
