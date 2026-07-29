from fastapi import FastAPI, HTTPException, File, UploadFile, Depends, Form
from backend.db import create_db_and_tables, create_async_engine, get_async_session
from backend.schemas import WordCreate, WordUpdate
from backend.models import Words
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select
import shutil
import os
import uuid
import tempfile

@asynccontextmanager
async def lifespan(app : FastAPI) :
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/words")
async def add_words(
    word: WordCreate,
    session : AsyncSession = Depends(get_async_session)
) :
    word_added = Words (
        word = word.word,
        meaning = word.meaning, 
        example = word.example
    )

    session.add(word_added)
    await session.commit()
    await session.refresh(word_added)

    return word_added

@app.get("/words/search")
async def search_word(
    q : str,
    session : AsyncSession = Depends(get_async_session)
) :
    res = await session.execute(select(Words).where(Words.word.like(f"{q}%")))

    words = res.scalars().all()

    word_data = []
    for word in words :
        word_data.append(
            {
                "id" : word.id,
                "word" : word.word,
                "meaning" : word.meaning,
                "example" : word.example,
                "created_at" : word.created_at
            }
        )

    return {"words" : word_data}

@app.patch("/words/{word_id}")
async def edit_word(
    word_id : int,
    updated_word: WordUpdate,
    session : AsyncSession = Depends(get_async_session)
) :
    res = await session.execute(select(Words).where(Words.id == word_id))

    word = res.scalar_one_or_none()

    if word is None:
        raise HTTPException(status_code=404, detail="WORD NOT FOUND")

    if updated_word.word is not None :
        word.word = updated_word.word
    if updated_word.meaning is not None :
        word.meaning = updated_word.meaning
    if updated_word.example is not None :
        word.example = updated_word.example

    await session.commit()
    await session.refresh(word)

    return word

@app.delete("/words/{word_id}")
async def delete_word(
    word_id : int,
    session : AsyncSession = Depends(get_async_session)
) :
    res = await session.execute(select(Words).where(Words.id == word_id))

    word = res.scalar_one_or_none()

    if word is None :
        raise HTTPException(status_code=404, detail="WORD NOT FOUND")

    await session.delete(word)
    await session.commit()

    return {"deleted" : word_id}

@app.get("/words")
async def get_all_words(session : AsyncSession = Depends(get_async_session)) :
    res = await session.execute(select(Words).order_by(Words.created_at.desc()))
    words = res.scalars().all()

    word_data = []
    for word in words :
        word_data.append(
            {
                "id" : word.id,
                "word" : word.word,
                "meaning" : word.meaning,
                "example" : word.example,
                "created_at" : word.created_at
            }
        )

    return {"words" : word_data}

@app.get("/words/{word_id}")
async def get_word(
    word_id : int,
    session : AsyncSession = Depends(get_async_session)
) :
    res = await session.execute(select(Words).where(Words.id == word_id))

    word = res.scalar_one_or_none()

    if word is None :
        raise HTTPException(status_code=404, detail="WORD NOT FOUND")

    return {"word" : word}