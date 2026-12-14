CREATE TABLE IF NOT EXISTS restaurants (
  restaurant_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  phone_number TEXT UNIQUE NOT NULL,
  street TEXT UNIQUE NOT NULL,
  city TEXT NOT NULL,
  state TEXT NOT NULL,
  postal_code VARCHAR(5) NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS inventory (
    inventory_id INTEGER PRIMARY KEY,
    name TEXT/*,
    vendor_id    ADD THIS LATER*/
);

CREATE TABLE IF NOT EXISTS customers (
  customer_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS accounting_ledger (
    transaction_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    previous_transaction_id INTEGER NOT NULL REFERENCES accounting_ledger(transaction_id),
    restaurant_id INTEGER REFERENCES restaurants(restaurant_id),
    transaction_amount INTEGER NOT NULL,
    previous_balance INTEGER NOT NULL,
    current_balance INTEGER NOT NULL,
    memo VARCHAR(255),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE IF NOT EXISTS menu (
    menu_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS restaurant_menu (
    PRIMARY KEY (restaurant_id, menu_id),
    restaurant_id INTEGER NOT NULL REFERENCES restaurants(restaurant_id),
    menu_id INTEGER NOT NULL REFERENCES menu(menu_id)
    
);

CREATE TABLE IF NOT EXISTS restaurant_inventory (
    PRIMARY KEY (restaurant_id, inventory_id),
    restaurant_id INTEGER NOT NULL REFERENCES restaurants(restaurant_id),
    inventory_id INTEGER REFERENCES inventory(inventory_id),
    amount INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS pizza_ingredients (
  ingredient_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  menu_id INTEGER REFERENCES menu(menu_id),
  name VARCHAR(25) NOT NULL,
  inventory_id INTEGER NOT NULL references inventory(inventory_id)
);

/*
CREATE TABLE IF NOT EXISTS customer_orders (
  customer_order_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
  pizza_id INTEGER REFERENCES pizzas(pizza_id),
  
  item_id INTEGER REFERENCES items(item_id),
  
);


CREATE TABLE IF NOT EXISTS payments (


);

CREATE TABLE IF NOT EXISTS vendors (
  vendor_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  
);


CREATE TABLE IF NOT EXISTS vendor_orders (
  vendor_order_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  vendor_id INTEGER NOT NULL REFERENCES vendors(vendor_id)
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS customer_information(
  customer_id INTEGER NOT NULL PRIMARY KEY REFERENCES customers(customer_id),
  street_address TEXT NOT NULL,
  state TEXT NOT NULL,
  zip_code INTEGER NOT NULL,
  phone_number INTEGER NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
*/