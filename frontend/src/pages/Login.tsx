import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'

const roles = ['ADMIN','DISPATCHER','INSTRUCTOR','CFI','CADET','MAINTENANCE_OFFICER']

export default function Login(){
  const [email,setEmail] = useState('user@example.com')
  const [role,setRole] = useState('CADET')
  const nav = useNavigate()
  function submit(e:any){
    e.preventDefault()
    localStorage.setItem('user_email', email)
    localStorage.setItem('user_role', role)
    nav('/')
  }
  return (
    <form onSubmit={submit} style={{padding:16}}>
      <h2>Mock Login</h2>
      <div><label>Email <input value={email} onChange={e=>setEmail(e.target.value)} /></label></div>
      <div><label>Role <select value={role} onChange={e=>setRole(e.target.value)}>{roles.map(r=><option key={r} value={r}>{r}</option>)}</select></label></div>
      <button className="button" type="submit">Login</button>
    </form>
  )
}
