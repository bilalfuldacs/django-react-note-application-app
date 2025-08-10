import React from 'react'
import { Form } from '../components/Form'
const Register = () => {
  return (
    <div className="form-container">
      <Form route="/api/register/" method="register" />
    </div>
  )
}

export default Register 