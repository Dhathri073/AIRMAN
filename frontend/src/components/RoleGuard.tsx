import React from 'react'

export default function RoleGuard({allowed, children}:{allowed:string[]; children:React.ReactNode}){
  const role = localStorage.getItem('user_role') || ''
  if(allowed.includes(role)) return <>{children}</>
  return null
}
