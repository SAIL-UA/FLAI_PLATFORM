# Web application built with **React**, **TypeScript**, and **Vite**.

<img src="https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg" width="100">

## Overview

Flood_Story is a frontend application designed to provide a modern and scalable user experience.  
Built with **Vite** for lightning-fast development, **TypeScript** for type safety, and **SWC** for optimized performance, it ensures a robust and efficient development workflow.

---

## Tech Stack

✅ **React** - Component-based UI library  
✅ **TypeScript** - Static typing for better reliability  
✅ **Vite** - Super-fast bundler for development  
✅ **SWC** - High-performance JavaScript/TypeScript compiler  
✅ **Tailwind CSS** (if used) - Utility-first CSS framework

---

## Getting Started

### 1️⃣ Configure Environment Variables

Create a `.env` file in the `Frontend` directory with the following content (replace values as needed):
```
VITE_API_BASE_URL=http://localhost:8000
VITE_MAPBOX_TOKEN=your_mapbox_api_key
```

> **Note:**  
> - `VITE_API_BASE_URL` should point to your backend server.  
> - `VITE_MAPBOX_TOKEN` is required for Mapbox map features.

### 2️⃣ Install Dependencies

From the `Frontend` directory, run:

```sh
npm install
```

### 3️⃣ Run the Development Server

```sh
npm run dev
```

The app will be available at **[http://localhost:5173](http://localhost:5173)**.

---

## Available Scripts

| Command           | Description                      |
| ----------------- | -------------------------------- |
| `npm run dev`     | Start the development server     |
| `npm run build`   | Build the project for production |
| `npm run preview` | Preview the production build     |
| `npm run lint`    | Run ESLint to check for errors   |

---

## Features

✔️ Modern UI with **React**  
✔️ Type safety with **TypeScript**  
✔️ High performance with **Vite + SWC**  
✔️ ESLint & Prettier for clean and formatted code  
✔️ Fully responsive design

---

## Contributing

Contributions are welcome! Feel free to fork the repository, create a new branch, and submit a pull request.
