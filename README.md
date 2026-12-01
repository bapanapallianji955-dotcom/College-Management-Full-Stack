# CampusOS — Full-stack College Management System

A React + Vite frontend and Express API backed by an on-disk SQLite database (using sql.js), with a private Python FastAPI service for admin analytics. Students can register, sign in, update profiles, and view their enrolled courses, fees, attendance and notices. Administrators can manage students, courses and enrollments, fee and attendance summaries, department/semester analytics, and print reports. Passwords are bcrypt-hashed and protected API endpoints enforce student/admin roles.

## Requirements and setup

Install Node.js 18 or newer (Node 20 LTS recommended).

```bash
npm install --include=dev
npm run build
npm start
```

Open http://localhost:3001. The server serves both the API and compiled React app. On the first run, it creates `data/campus.sqlite`, a local signing key, demo records, and example courses for each department. Existing databases receive the course catalog once without duplicating existing course codes. The data directory is not included in the archive.

## Run with Docker

Install Docker Desktop, then from the project directory run:

```bash
docker compose up --build
```

Open http://localhost:3001. Compose starts the app and its private analytics service; SQLite data persists in the `campus-data` volume. Use `docker compose down` to stop the services. Removing the volume with `docker compose down -v` permanently deletes the database.

The admin Reports page calls the Python analytics service through the Express API. The service calculates weighted attendance, fee collection, and student counts by department and semester. It receives aggregated profile and record fields only; it is not exposed on the host.

For development, run `npm run server` in one terminal and `npm run dev` in another; open the Vite URL (usually http://localhost:5173). Vite proxies `/api` to port 3001. The default server binds to localhost; set `PORT`, `HOST`, `DATA_DIR`, and optionally `JWT_SECRET` through environment variables as needed. If using a different API port, adjust the Vite proxy in `vite.config.js`.

To use admin analytics outside Docker, start the Python service in a separate terminal:

```bash
python -m pip install -r analytics/requirements.txt
python -m uvicorn main:app --app-dir analytics --host 127.0.0.1 --port 8000
```

## Demo credentials

- Student: `STU2025001` or `aarav@example.com` / `student123` — choose **Computer Science** and **Semester 4** at sign-in
- Admin: `admin` / `admin123`

These accounts are seeded only when the database is first created. You can set `DEMO_ADMIN_PASSWORD` before the first start to choose a different initial admin password. Delete the data directory to reset the demo; doing so permanently deletes all records. Old localStorage data is not imported.

## API overview

- `POST /api/auth/register`, `POST /api/auth/login`
- `GET /api/me`, `GET /api/data`, `PUT /api/profile`
- Admin: `GET /api/reports/analytics` (requires the Python analytics service)
- Admin: `POST /api/students`, `PUT /api/students/:id`, `DELETE /api/students/:id`
- Admin: `POST /api/courses`, `PUT /api/courses/:id`, `DELETE /api/courses/:id` (pass `studentIds` for enrollments)
- Admin: `POST /api/fees`, `PUT /api/fees/:id`, `POST /api/attendance`, `PUT /api/attendance/:id`

Authenticated requests use `Authorization: Bearer <token>`. The browser stores the token in sessionStorage. SQLite is loaded in memory and persisted to disk after each transaction; use only one server process with a given data directory.

## Important limitations

This is a functional educational demo, not a production-ready deployment. Default credentials are public and must not be used with real records. Before deployment implement HTTPS, login rate limiting, stronger input validation and security monitoring, secure token/session lifecycle and revocation, database backups, account administration and password reset, and a multi-user production database setup. No payment processing, password recovery, or fee/attendance history editing is provided. Do not store real student information without appropriate security and privacy review.
