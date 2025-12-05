CREATE TABLE IF NOT EXISTS companies (
    id VARCHAR(255) PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    handle VARCHAR(255),
    logo_url VARCHAR(1024),
    access_token TEXT,
    refresh_token TEXT,
    token_expires_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS trustscores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company_id VARCHAR(255),
    score INT,
    total_revenue FLOAT,
    average_basket FLOAT,
    order_count INT,
    customer_count INT,
    calculated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX (company_id),
    FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE
);
