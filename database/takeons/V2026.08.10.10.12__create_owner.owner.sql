
CREATE TABLE owner.owner (
	name VARCHAR(100) NOT NULL, 
	phone_number VARCHAR NOT NULL, 
	email_address VARCHAR NOT NULL, 
	inspector_status inspector_status NOT NULL, 
	address_id INTEGER NOT NULL, 
	id SERIAL NOT NULL, 
	created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT now() NOT NULL, 
	updated_at TIMESTAMP WITHOUT TIME ZONE, 
	PRIMARY KEY (id), 
	FOREIGN KEY(address_id) REFERENCES owner.address (id)
)

