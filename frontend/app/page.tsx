"use client";

import { useState, useEffect } from "react";

export default function Home() {

  const [url, setUrl] = useState("");
  const [videos, setVideos] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/videos")
      .then((res) => res.json())
      .then((data) => setVideos(data));
  }, []);

  const generate = async () => {

    const response = await fetch(
      "http://127.0.0.1:8000/generate",
      {
        method: "POST",
        headers: {
          "Content-Type":"application/json"
        },
        body: JSON.stringify({
          url
        })
      }
    );

    const data = await response.json();

    alert(
  `${data.message}\n${data.title}`
);
  };

  return (
    <main className="min-h-screen flex flex-col items-center justify-center p-8">

      <h1 className="text-6xl font-bold">
        ORLA
      </h1>

      <p className="mt-3 text-gray-500">
        Create Once. Publish Everywhere.
      </p>

      <input
        className="border p-3 mt-8 w-full max-w-xl rounded-lg"
        placeholder="Paste YouTube URL"
        value={url}
        onChange={(e)=>setUrl(e.target.value)}
      />

      <button
        onClick={generate}
        className="mt-4 px-6 py-3 bg-black text-white rounded-lg"
      >
        Generate Shorts
      </button>

      <h2 className="text-2xl font-bold mt-8">
        Downloaded Videos
      </h2>

      <ul className="mt-4">
        {videos.map((video: any, index) => (
        <li key={index}>
          • {video.title}
        </li>
        ))}
      </ul>

    </main>
  );
}