curl "https://ws-7xo80ac4ecf06fkq.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/responses" \
  -H "Authorization: Bearer sk-ws-H.XRDRRLP.L2oL.MEUCIH6AX9h-dLLMF8By5kLC4hY3kEeWQG2BsguTLJZ1BI2hAiEAlqzHzf0LvIB9m2EBrpVIlOQ8iMhgXVGUevoOuLwD_Ik" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen4-max",
    "input": "今天星期几？"
  }' > bailian-api-resp.json

