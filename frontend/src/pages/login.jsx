import React from 'react'
import { Form } from '../components/Form'

const Login = () => {
  return (
    <div className="form-container">
      <Form route="/api/token/" method="login" />
    </div>
  )
}

export default Login
