from database import init_db, get_session
from models import ContactCreate, ContactResponse, Contact, ContactPatch
from typing import Annotated
from sqlalchemy import select
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn

app = FastAPI()

SessionDep = Annotated[AsyncSession, Depends(get_session)]

@app.on_event('startup')
async def create_db():
    await init_db()
    print('дб создана!!')

@app.post('/contacts', response_model=ContactResponse)
async def create_contact(contact: ContactCreate, session: SessionDep):
    new_contact = Contact(
        name=contact.name,
        phone=contact.phone,
        email=contact.email
    )
    session.add(new_contact)
    await session.commit()
    await session.refresh(new_contact)
    return new_contact

@app.get('/contacts', response_model=list[ContactResponse])
async def get_contacts(session: SessionDep):
    contacts = await session.scalars(select(Contact))
    return contacts.all()

@app.get('/contacts/{contact_id}', response_model=ContactResponse)
async def get_contact(contact_id: int, session: SessionDep):
    new_contact = await session.scalar(select(Contact).where(Contact.id == contact_id))
    if not new_contact:
        raise HTTPException(status_code=404)
    return new_contact

@app.put('/contacts/{contact_id}', response_model=ContactResponse)
async def update_contact(contact_id: int, contact_data: ContactCreate, session: SessionDep):
    old_contact = await session.scalar(select(Contact).where(Contact.id == contact_id))
    if not old_contact:
        raise HTTPException(status_code=404)
    old_contact.name = contact_data.name
    old_contact.phone = contact_data.phone
    old_contact.email = contact_data.email
    await session.commit()
    await session.refresh(old_contact)
    return old_contact
@app.patch('/contacts/{contact_id}/favorite', response_model=ContactResponse)
async def update_favourite(contact_id: int, session: SessionDep, patch_data: ContactPatch):
    contact = await session.scalar(select(Contact).where(Contact.id == contact_id))
    if not contact:
        raise HTTPException(status_code=404)
    if patch_data.name is not None:
        contact.name = patch_data.name
    if patch_data.phone is not None:
        contact.phone = patch_data.phone
    if patch_data.email is not None:
        contact.email = patch_data.email
    if patch_data.favourite is not None:
        contact.favourite = patch_data.favourite
    await session.commit()
    await session.refresh(contact)
    return contact

@app.delete('/contacts/{contact_id}')
async def delete_contact(contact_id: int, session: SessionDep):
    contact = await session.scalar(select(Contact).where(Contact.id == contact_id))
    await session.delete(contact)
    await session.commit()
    return {'message': f'{contact_id} delete'}

@app.get('/contacts/search/', response_model=list[ContactResponse])
async def search_contacts(q: str, session: SessionDep):
    contacts = await session.scalars(select(Contact).where(Contact.name.contains(q)))
    return contacts.all()


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)