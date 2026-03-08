import { Layout } from '@/components/Layout'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'

export function HomePage() {
  return (
    <Layout title="Início">
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        <Card>
          <CardHeader>
            <CardTitle>Bem-vindo</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-muted-foreground">
              Template base configurado e pronto para uso.
            </p>
          </CardContent>
        </Card>
      </div>
    </Layout>
  )
}
