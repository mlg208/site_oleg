CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    type TEXT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    category_id TEXT,
    category_name TEXT, 
    description TEXT,
    brand TEXT,
    model TEXT,
    material TEXT, -- общее поле
    upper_material TEXT,
    sole_material TEXT,
    closure TEXT,
    purpose TEXT,
    color TEXT,
    country TEXT,
    season TEXT,
    sizes TEXT,
    images JSONB DEFAULT '[]'::jsonb, -- храним как JSON 
    files_info JSONB DEFAULT '[]'::jsonb, -- для данных о файлах
    badges JSONB DEFAULT '[]'::jsonb, -- для тегов (new, sale и т.д.)
    sku TEXT,
    stock INTEGER DEFAULT 0,
    is_new BOOLEAN DEFAULT FALSE,
    in_stock BOOLEAN DEFAULT FALSE,
    is_on_sale BOOLEAN DEFAULT FALSE,
    old_price INTEGER,
    discount_percent INTEGER,
    sale_name TEXT
);