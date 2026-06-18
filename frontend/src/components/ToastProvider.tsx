import React, { createContext, useContext, useState } from 'react'

const ToastContext = createContext<{push:(m:string)=>void}|undefined>(undefined)

export function useToast(){
  const ctx = useContext(ToastContext)
  if(!ctx) throw new Error('useToast must be used in ToastProvider')
  return ctx
}

export default function ToastProvider({children}:{children:React.ReactNode}){
  const [toasts, setToasts] = useState<string[]>([])
  function push(m:string){
    setToasts(t=>[m,...t])
    setTimeout(()=>setToasts(t=>t.slice(0,-1)),3000)
  }
  return (
    <ToastContext.Provider value={{push}}>
      {children}
      <div style={{position:'fixed',right:16,top:16,zIndex:999}}>
        {toasts.map((t,i)=>(<div key={i} style={{background:'#111',color:'#fff',padding:8,marginTop:8,borderRadius:6}}>{t}</div>))}
      </div>
    </ToastContext.Provider>
  )
}
