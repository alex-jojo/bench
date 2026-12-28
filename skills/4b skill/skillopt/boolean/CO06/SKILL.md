

if (directory after 'sdk/src/' is 'payments') then label is '@example/payments'

if (path starts with 'sdk/tests/') then label is '@example/core'

if (filename ends with '.py') then label is '@example/quality'

else label is '@example/core'
