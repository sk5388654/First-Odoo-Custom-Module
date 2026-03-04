import React from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { routes } from './Routes/Routes'

function App() {
  // When the portal is mounted under Odoo the URL is
  // /first_odoo_custom_module/portal, so the router needs a basename
  // so that "/" inside React corresponds to that path.
  return (
    <BrowserRouter basename="/first_odoo_custom_module/portal">
      <Routes>
        {routes.map((route) => (
          <Route key={route.path} path={route.path} element={route.element} />
        ))}
      </Routes>
    </BrowserRouter>
  )
}

export default App
