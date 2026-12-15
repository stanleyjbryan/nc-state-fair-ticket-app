-- BUS 442 Final Project
-- Stanley Bryan 
-- Due 12/09/2026

create schema finalprojectdb;

use finalprojectdb;

create table finalprojectdb.fair_ticket_sales (
    transactionid int primary key,
    customername varchar(100),
    tickettype varchar(50),
    quantity int,
    unitprice decimal(10,2),
    total decimal(10,2)
);

create table finalprojectdb.ticket_price (
    tickettype varchar(50) primary key,
    price int
);