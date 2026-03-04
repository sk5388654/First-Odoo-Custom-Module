import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],

  // ensure all asset URLs are prefixed so they can be served from
  // /first_odoo_custom_module/static/* when deployed under Odoo
  base: '/first_odoo_custom_module/static/',

  build: {
    outDir: path.resolve(__dirname, '../static/dist'),
    emptyOutDir: true,

    rollupOptions: {
      output: {
        // Generate a single JS bundle
        entryFileNames: 'first_odoo_custom_module.js',
        // Generate a single CSS bundle
        assetFileNames: (assetInfo) => {
          if (assetInfo.name.endsWith('.css')) {
            return 'first_odoo_custom_module.css'
          }
          return assetInfo.name
        }
      }
    }
  },

  server: {
    port: 5173,
    open: false,
    cors: true,
    // Proxy API requests to Odoo backend
    proxy: {
      '/first_odoo_custom_module': {
        target: 'http://localhost:8069',
        changeOrigin: true,
        secure: false
      }
    }
  }
})
