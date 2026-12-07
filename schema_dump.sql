--
-- PostgreSQL database dump
--

\restrict 3S3d3fAJi5YRqT6P6LH98GDRSQfmedDqKcAWytW63vfUmXhhvx4eoVA7GHFDwCG

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.0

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
-- Name: games; Type: TABLE; Schema: public; Owner: cs457finalproject
--

CREATE TABLE public.games (
    game_id integer NOT NULL,
    name character varying(255) NOT NULL,
    release_year integer,
    genre_id integer,
    platform_id integer,
    publisher_id integer
);


ALTER TABLE public.games OWNER TO cs457finalproject;

--
-- Name: games_game_id_seq; Type: SEQUENCE; Schema: public; Owner: cs457finalproject
--

CREATE SEQUENCE public.games_game_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.games_game_id_seq OWNER TO cs457finalproject;

--
-- Name: games_game_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: cs457finalproject
--

ALTER SEQUENCE public.games_game_id_seq OWNED BY public.games.game_id;


--
-- Name: genres; Type: TABLE; Schema: public; Owner: cs457finalproject
--

CREATE TABLE public.genres (
    genre_id integer NOT NULL,
    genre_name character varying(255) NOT NULL
);


ALTER TABLE public.genres OWNER TO cs457finalproject;

--
-- Name: genres_genre_id_seq; Type: SEQUENCE; Schema: public; Owner: cs457finalproject
--

CREATE SEQUENCE public.genres_genre_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.genres_genre_id_seq OWNER TO cs457finalproject;

--
-- Name: genres_genre_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: cs457finalproject
--

ALTER SEQUENCE public.genres_genre_id_seq OWNED BY public.genres.genre_id;


--
-- Name: platforms; Type: TABLE; Schema: public; Owner: cs457finalproject
--

CREATE TABLE public.platforms (
    platform_id integer NOT NULL,
    platform_name character varying(255) NOT NULL
);


ALTER TABLE public.platforms OWNER TO cs457finalproject;

--
-- Name: platforms_platform_id_seq; Type: SEQUENCE; Schema: public; Owner: cs457finalproject
--

CREATE SEQUENCE public.platforms_platform_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.platforms_platform_id_seq OWNER TO cs457finalproject;

--
-- Name: platforms_platform_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: cs457finalproject
--

ALTER SEQUENCE public.platforms_platform_id_seq OWNED BY public.platforms.platform_id;


--
-- Name: publishers; Type: TABLE; Schema: public; Owner: cs457finalproject
--

CREATE TABLE public.publishers (
    publisher_id integer NOT NULL,
    publisher_name character varying(255) NOT NULL
);


ALTER TABLE public.publishers OWNER TO cs457finalproject;

--
-- Name: publishers_publisher_id_seq; Type: SEQUENCE; Schema: public; Owner: cs457finalproject
--

CREATE SEQUENCE public.publishers_publisher_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.publishers_publisher_id_seq OWNER TO cs457finalproject;

--
-- Name: publishers_publisher_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: cs457finalproject
--

ALTER SEQUENCE public.publishers_publisher_id_seq OWNED BY public.publishers.publisher_id;


--
-- Name: sales; Type: TABLE; Schema: public; Owner: cs457finalproject
--

CREATE TABLE public.sales (
    game_id integer NOT NULL,
    na_sales numeric,
    eu_sales numeric,
    jp_sales numeric,
    global_sales numeric,
    CONSTRAINT sales_eu_sales_check CHECK ((eu_sales >= (0)::numeric)),
    CONSTRAINT sales_global_sales_check CHECK ((global_sales >= (0)::numeric)),
    CONSTRAINT sales_jp_sales_check CHECK ((jp_sales >= (0)::numeric)),
    CONSTRAINT sales_na_sales_check CHECK ((na_sales >= (0)::numeric))
);


ALTER TABLE public.sales OWNER TO cs457finalproject;

--
-- Name: games game_id; Type: DEFAULT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.games ALTER COLUMN game_id SET DEFAULT nextval('public.games_game_id_seq'::regclass);


--
-- Name: genres genre_id; Type: DEFAULT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.genres ALTER COLUMN genre_id SET DEFAULT nextval('public.genres_genre_id_seq'::regclass);


--
-- Name: platforms platform_id; Type: DEFAULT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.platforms ALTER COLUMN platform_id SET DEFAULT nextval('public.platforms_platform_id_seq'::regclass);


--
-- Name: publishers publisher_id; Type: DEFAULT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.publishers ALTER COLUMN publisher_id SET DEFAULT nextval('public.publishers_publisher_id_seq'::regclass);


--
-- Name: games games_pkey; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.games
    ADD CONSTRAINT games_pkey PRIMARY KEY (game_id);


--
-- Name: genres genres_genre_name_key; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.genres
    ADD CONSTRAINT genres_genre_name_key UNIQUE (genre_name);


--
-- Name: genres genres_pkey; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.genres
    ADD CONSTRAINT genres_pkey PRIMARY KEY (genre_id);


--
-- Name: platforms platforms_pkey; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.platforms
    ADD CONSTRAINT platforms_pkey PRIMARY KEY (platform_id);


--
-- Name: platforms platforms_platform_name_key; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.platforms
    ADD CONSTRAINT platforms_platform_name_key UNIQUE (platform_name);


--
-- Name: publishers publishers_pkey; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.publishers
    ADD CONSTRAINT publishers_pkey PRIMARY KEY (publisher_id);


--
-- Name: publishers publishers_publisher_name_key; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.publishers
    ADD CONSTRAINT publishers_publisher_name_key UNIQUE (publisher_name);


--
-- Name: sales sales_pkey; Type: CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.sales
    ADD CONSTRAINT sales_pkey PRIMARY KEY (game_id);


--
-- Name: games games_genre_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.games
    ADD CONSTRAINT games_genre_id_fkey FOREIGN KEY (genre_id) REFERENCES public.genres(genre_id);


--
-- Name: games games_platform_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.games
    ADD CONSTRAINT games_platform_id_fkey FOREIGN KEY (platform_id) REFERENCES public.platforms(platform_id);


--
-- Name: games games_publisher_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.games
    ADD CONSTRAINT games_publisher_id_fkey FOREIGN KEY (publisher_id) REFERENCES public.publishers(publisher_id);


--
-- Name: sales sales_game_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: cs457finalproject
--

ALTER TABLE ONLY public.sales
    ADD CONSTRAINT sales_game_id_fkey FOREIGN KEY (game_id) REFERENCES public.games(game_id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict 3S3d3fAJi5YRqT6P6LH98GDRSQfmedDqKcAWytW63vfUmXhhvx4eoVA7GHFDwCG

ALTER TABLE public.games
ADD CONSTRAINT games_name_platform_key UNIQUE (name, platform_id);