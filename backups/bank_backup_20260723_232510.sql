--
-- PostgreSQL database dump
--

\restrict eOg20qHIKl7XLMtSRTuRgxHAmNlcbVwCveLe6c5R8nlhveKdbmZhjoKsghrvSHd

-- Dumped from database version 18.4
-- Dumped by pg_dump version 18.4

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: accounts; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.accounts (
    id integer NOT NULL,
    customer_id integer NOT NULL,
    account_number character varying(50) NOT NULL,
    account_type character varying(30),
    balance numeric(12,2) DEFAULT 0,
    currency character varying(10) DEFAULT 'LKR'::character varying,
    status character varying(20) DEFAULT 'ACTIVE'::character varying
);


ALTER TABLE public.accounts OWNER TO postgres;

--
-- Name: accounts_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.accounts_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.accounts_id_seq OWNER TO postgres;

--
-- Name: accounts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.accounts_id_seq OWNED BY public.accounts.id;


--
-- Name: audit_logs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.audit_logs (
    id integer NOT NULL,
    action text,
    username character varying(50),
    log_time timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.audit_logs OWNER TO postgres;

--
-- Name: audit_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.audit_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_logs_id_seq OWNER TO postgres;

--
-- Name: audit_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.audit_logs_id_seq OWNED BY public.audit_logs.id;


--
-- Name: customers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.customers (
    id integer NOT NULL,
    username character varying(50) NOT NULL,
    email character varying(100) NOT NULL,
    password_hash text NOT NULL,
    phone character varying(20),
    role character varying(20) DEFAULT 'customer'::character varying,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.customers OWNER TO postgres;

--
-- Name: customers_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.customers_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.customers_id_seq OWNER TO postgres;

--
-- Name: customers_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.customers_id_seq OWNED BY public.customers.id;


--
-- Name: external_transfers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.external_transfers (
    id integer NOT NULL,
    transaction_id integer NOT NULL,
    bank_code character varying(50) NOT NULL,
    receiver_account character varying(50) NOT NULL,
    digital_signature text,
    certificate text,
    status character varying(30),
    transfer_time timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.external_transfers OWNER TO postgres;

--
-- Name: external_transfers_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.external_transfers_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.external_transfers_id_seq OWNER TO postgres;

--
-- Name: external_transfers_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.external_transfers_id_seq OWNED BY public.external_transfers.id;


--
-- Name: fraud_alerts; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.fraud_alerts (
    id integer NOT NULL,
    transaction_id integer NOT NULL,
    risk_score numeric(5,2),
    risk_level character varying(20),
    reason text,
    action_taken text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.fraud_alerts OWNER TO postgres;

--
-- Name: fraud_alerts_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.fraud_alerts_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.fraud_alerts_id_seq OWNER TO postgres;

--
-- Name: fraud_alerts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.fraud_alerts_id_seq OWNED BY public.fraud_alerts.id;


--
-- Name: login_history; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.login_history (
    id integer NOT NULL,
    customer_id integer,
    ip_address character varying(50),
    login_time timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    status character varying(30)
);


ALTER TABLE public.login_history OWNER TO postgres;

--
-- Name: login_history_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.login_history_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.login_history_id_seq OWNER TO postgres;

--
-- Name: login_history_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.login_history_id_seq OWNED BY public.login_history.id;


--
-- Name: transactions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.transactions (
    id integer NOT NULL,
    transaction_id character varying(100) NOT NULL,
    sender_account character varying(50),
    receiver_account character varying(50),
    receiver_bank character varying(100),
    amount numeric(12,2) NOT NULL,
    currency character varying(10) DEFAULT 'LKR'::character varying,
    transaction_type character varying(30),
    country character varying(50) DEFAULT 'SRI_LANKA'::character varying,
    transaction_count integer DEFAULT 0,
    status character varying(30),
    transaction_hash text,
    transaction_time timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT transactions_transaction_type_check CHECK (((transaction_type)::text = ANY ((ARRAY['DEPOSIT'::character varying, 'WITHDRAWAL'::character varying, 'TRANSFER'::character varying, 'EXTERNAL_TRANSFER'::character varying])::text[])))
);


ALTER TABLE public.transactions OWNER TO postgres;

--
-- Name: transactions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.transactions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.transactions_id_seq OWNER TO postgres;

--
-- Name: transactions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.transactions_id_seq OWNED BY public.transactions.id;


--
-- Name: accounts id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts ALTER COLUMN id SET DEFAULT nextval('public.accounts_id_seq'::regclass);


--
-- Name: audit_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs ALTER COLUMN id SET DEFAULT nextval('public.audit_logs_id_seq'::regclass);


--
-- Name: customers id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers ALTER COLUMN id SET DEFAULT nextval('public.customers_id_seq'::regclass);


--
-- Name: external_transfers id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.external_transfers ALTER COLUMN id SET DEFAULT nextval('public.external_transfers_id_seq'::regclass);


--
-- Name: fraud_alerts id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.fraud_alerts ALTER COLUMN id SET DEFAULT nextval('public.fraud_alerts_id_seq'::regclass);


--
-- Name: login_history id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.login_history ALTER COLUMN id SET DEFAULT nextval('public.login_history_id_seq'::regclass);


--
-- Name: transactions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions ALTER COLUMN id SET DEFAULT nextval('public.transactions_id_seq'::regclass);


--
-- Data for Name: accounts; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.accounts (id, customer_id, account_number, account_type, balance, currency, status) FROM stdin;
1	1	100000000001	Savings	500000.00	LKR	ACTIVE
2	2	100000000002	Current	250000.00	LKR	ACTIVE
3	1	100000000003	Savings	1000000.00	USD	ACTIVE
4	4	10000030	SAVINGS	50000.00	LKR	ACTIVE
6	7	30000002	SAVINGS	10000.00	LKR	ACTIVE
5	6	30000001	SAVINGS	52000.00	LKR	ACTIVE
7	8	40000001	SAVINGS	42000.00	LKR	ACTIVE
8	9	40000002	SAVINGS	20000.00	LKR	ACTIVE
\.


--
-- Data for Name: audit_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.audit_logs (id, action, username, log_time) FROM stdin;
1	USER_REGISTER	alice	2026-07-22 06:24:02.107715
2	TRANSFER_CREATED	alice	2026-07-22 06:24:02.107715
3	FRAUD_BLOCKED	admin	2026-07-22 06:24:02.107715
4	Large transaction blocked by fraud detection	manjitha_test	2026-07-23 12:35:23.194556
\.


--
-- Data for Name: customers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.customers (id, username, email, password_hash, phone, role, created_at) FROM stdin;
1	alice	alice@gmail.com	hashed_password	0771234567	customer	2026-07-22 06:24:02.03745
2	bob	bob@gmail.com	hashed_password	0777654321	customer	2026-07-22 06:24:02.03745
3	admin	admin@bank.com	admin_hash	0779999999	admin	2026-07-22 06:24:02.03745
4	chalidu	chaliduw@test.com	hashed_password	0766503910	customer	2026-07-22 16:18:35.145298
6	bob_test001	bob_test001@test.com	hash123	\N	customer	2026-07-23 08:24:16.435014
7	john_test001	john_test001@test.com	hash123	\N	customer	2026-07-23 08:24:16.664676
8	bob_test002	bob_test002@test.com	hash123	\N	customer	2026-07-23 08:37:25.170803
9	john_test002	john_test002@test.com	hash123	\N	customer	2026-07-23 08:37:25.254215
10	Minara	chali@test.com	$argon2id$v=19$m=65536,t=3,p=4$TPyqUVwtUdGhStlDywhWzw$8todPH/LjrUr8hTVAdPC5441JqNRD7QgQiJ/PmLEhuc	0771234327	customer	2026-07-23 11:11:20.174392
11	manjitha_test	manjitha@test.com	$argon2id$v=19$m=65536,t=3,p=4$UpwKF4INf0MAEzbuwnc9iA$uwNgBw9jzU7RUkAKXLjuJkIig+PgEccdNsx5EfQI8Ow	0771923567	customer	2026-07-23 11:27:35.425213
12	login_test	login@test.com	$argon2id$v=19$m=65536,t=3,p=4$2HyHKdzB2fmzq++kmkbehQ$5t/7S3Cj5jwB+1op53dccULwIJ8T/DDiLs4i8dSCbTM	0771111111	customer	2026-07-23 12:36:20.909309
\.


--
-- Data for Name: external_transfers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.external_transfers (id, transaction_id, bank_code, receiver_account, digital_signature, certificate, status, transfer_time) FROM stdin;
1	4	BANK001	999999999999	SIGNED_RSA_HASH	CERT_BANK001_RSA	SUCCESS	2026-07-22 06:24:02.091736
\.


--
-- Data for Name: fraud_alerts; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.fraud_alerts (id, transaction_id, risk_score, risk_level, reason, action_taken, created_at) FROM stdin;
1	4	95.00	HIGH	Large transaction amount and suspicious country	BLOCKED	2026-07-22 06:24:02.091736
2	12	100.00	HIGH	[{'fraud': True, 'reason': 'Large transaction amount detected'}, {'fraud': True, 'reason': 'Too many transactions detected'}, {'fraud': True, 'reason': 'Suspicious country'}]	TRANSACTION BLOCKED	2026-07-23 12:17:21.512594
\.


--
-- Data for Name: login_history; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.login_history (id, customer_id, ip_address, login_time, status) FROM stdin;
1	1	192.168.1.10	2026-07-22 06:24:02.107715	SUCCESS
2	2	192.168.1.20	2026-07-22 06:24:02.107715	FAILED
3	12	127.0.0.1	2026-07-23 12:36:21.074518	SUCCESS
\.


--
-- Data for Name: transactions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.transactions (id, transaction_id, sender_account, receiver_account, receiver_bank, amount, currency, transaction_type, country, transaction_count, status, transaction_hash, transaction_time) FROM stdin;
1	TXN001	100000000001	100000000002	\N	50000.00	LKR	TRANSFER	SRI_LANKA	1	SUCCESS	HASH001	2026-07-22 06:24:02.084585
2	TXN002	100000000002	\N	\N	20000.00	LKR	WITHDRAWAL	SRI_LANKA	2	SUCCESS	HASH002	2026-07-22 06:24:02.084585
3	TXN003	\N	100000000001	\N	100000.00	LKR	DEPOSIT	SRI_LANKA	1	SUCCESS	HASH003	2026-07-22 06:24:02.084585
4	TXN004	100000000003	999999999999	BANK001	600000.00	USD	TRANSFER	HIGH_RISK	10	BLOCKED	HASH004	2026-07-22 06:24:02.084585
5	083d64a8-74ef-465e-a456-b8686d89ae72	\N	30000001	INTERNAL_BANK	5000.00	LKR	DEPOSIT	SRI_LANKA	1	SUCCESS	\N	2026-07-23 08:24:16.698448
6	d3fdd466-1641-486c-9cdb-c655fefb8e90	30000001	\N	INTERNAL_BANK	3000.00	LKR	WITHDRAWAL	SRI_LANKA	1	SUCCESS	\N	2026-07-23 08:24:16.76124
7	44744fef-dc16-4a93-bae0-2e5e0271b9e1	\N	40000001	INTERNAL_BANK	5000.00	LKR	DEPOSIT	SRI_LANKA	1	SUCCESS	\N	2026-07-23 08:37:25.26924
8	6c850d45-dc21-449e-930b-d0ce45cbb84b	40000001	\N	INTERNAL_BANK	3000.00	LKR	WITHDRAWAL	SRI_LANKA	1	SUCCESS	\N	2026-07-23 08:37:25.279585
9	4c4f8915-b504-4a7f-baeb-b6391f779392	40000001	40000002	INTERNAL_BANK	10000.00	LKR	TRANSFER	SRI_LANKA	1	SUCCESS	\N	2026-07-23 08:37:25.294236
10	6a1b0474-f194-4d1c-8cbc-ca6d59c798f3	40000001	EXT123456	BOC	2000.00	LKR	EXTERNAL_TRANSFER	INTERNATIONAL	1	SUCCESS	\N	2026-07-23 08:37:25.298241
11	TX10001	ACC1001	ACC2002	BANK001	50000.00	LKR	TRANSFER	SRI_LANKA	0	SUCCESS	\N	2026-07-23 11:27:35.558684
12	TX_FRAUD_001	ACC1001	ACC9999	BANK001	900000.00	LKR	TRANSFER	SRI_LANKA	0	BLOCKED	\N	2026-07-23 12:17:21.436151
\.


--
-- Name: accounts_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.accounts_id_seq', 8, true);


--
-- Name: audit_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.audit_logs_id_seq', 4, true);


--
-- Name: customers_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.customers_id_seq', 12, true);


--
-- Name: external_transfers_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.external_transfers_id_seq', 1, true);


--
-- Name: fraud_alerts_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.fraud_alerts_id_seq', 2, true);


--
-- Name: login_history_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.login_history_id_seq', 3, true);


--
-- Name: transactions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.transactions_id_seq', 12, true);


--
-- Name: accounts accounts_account_number_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts
    ADD CONSTRAINT accounts_account_number_key UNIQUE (account_number);


--
-- Name: accounts accounts_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts
    ADD CONSTRAINT accounts_pkey PRIMARY KEY (id);


--
-- Name: audit_logs audit_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_pkey PRIMARY KEY (id);


--
-- Name: customers customers_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers
    ADD CONSTRAINT customers_email_key UNIQUE (email);


--
-- Name: customers customers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers
    ADD CONSTRAINT customers_pkey PRIMARY KEY (id);


--
-- Name: customers customers_username_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers
    ADD CONSTRAINT customers_username_key UNIQUE (username);


--
-- Name: external_transfers external_transfers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.external_transfers
    ADD CONSTRAINT external_transfers_pkey PRIMARY KEY (id);


--
-- Name: fraud_alerts fraud_alerts_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.fraud_alerts
    ADD CONSTRAINT fraud_alerts_pkey PRIMARY KEY (id);


--
-- Name: login_history login_history_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.login_history
    ADD CONSTRAINT login_history_pkey PRIMARY KEY (id);


--
-- Name: transactions transactions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions
    ADD CONSTRAINT transactions_pkey PRIMARY KEY (id);


--
-- Name: transactions transactions_transaction_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions
    ADD CONSTRAINT transactions_transaction_id_key UNIQUE (transaction_id);


--
-- Name: accounts accounts_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts
    ADD CONSTRAINT accounts_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customers(id);


--
-- Name: external_transfers external_transfers_transaction_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.external_transfers
    ADD CONSTRAINT external_transfers_transaction_id_fkey FOREIGN KEY (transaction_id) REFERENCES public.transactions(id);


--
-- Name: fraud_alerts fraud_alerts_transaction_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.fraud_alerts
    ADD CONSTRAINT fraud_alerts_transaction_id_fkey FOREIGN KEY (transaction_id) REFERENCES public.transactions(id);


--
-- Name: login_history login_history_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.login_history
    ADD CONSTRAINT login_history_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customers(id);


--
-- PostgreSQL database dump complete
--

\unrestrict eOg20qHIKl7XLMtSRTuRgxHAmNlcbVwCveLe6c5R8nlhveKdbmZhjoKsghrvSHd

