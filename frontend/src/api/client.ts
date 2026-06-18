import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json'
  }
})

export function authHeaders(){
  const email = localStorage.getItem('user_email')
  const role = localStorage.getItem('user_role')
  return email && role ? { 'X-User-Email': email, 'X-User-Role': role } : {}
}
